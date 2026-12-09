#!/bin/bash
# Run the hit-problem scans on one AWS EC2 instance, from a laptop with the AWS CLI. Usage: cloud/aws.sh COMMAND
#   login                 aws sso login for the profile (opens a browser)
#   quota                 the account's vCPU limits for R-type (memory) instances, on-demand and spot
#   price [TYPE]          current spot prices of TYPE (default r7i.8xlarge) in each zone, and the on-demand price
#   launch                start the instance; it sets itself up and runs the queue (see the settings below)
#   userdata              print the first-boot script (to paste into the console's "User data" box instead of launch)
#   status                one screen from the instance: memory, each degree's stage and progress, results
#   log N                 the last lines of degree N's log
#   ssh                   a shell on the instance
#   fetch                 copy results/ (invariants, scan lines, pairings) to cloud-results/ and fast/inv/
#   stop | start          stop (pay only for the disk) or start the instance; the queue resumes from checkpoints
#   resize TYPE           (on-demand only) stop, change the instance type, start: e.g. more memory mid-run
#   migrate TYPE          (spot too) stop, image the disk, start a TYPE instance (MARKET) from it, move the address
#   terminate             end everything: instance, disk, spot request, address (asks first)
# Settings (environment): PROFILE (AWS profile; or put PROFILE=... in ~/.hit-cloud/config), REGION (us-east-1),
# TYPE (r7i.8xlarge: 32 vCPU, 256 GiB), MARKET (spot | ondemand), DISK_GB (600), QUEUE (degree:kernel-degree pairs,
# smallest first), JOBS (2 at a time), THREADS (auto = cpus / JOBS), BUDGET_MB (4096), CKPT_EVERY (7200 s), AUTO_STOP (1),
# COMMIT (the repo commit to run; default: the current origin/main).
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
CONF=$HOME/.hit-cloud; mkdir -p "$CONF"
[ -f "$CONF/config" ] && . "$CONF/config"
PROFILE=${PROFILE:-default}; REGION=${REGION:-us-east-1}
KEY=$HOME/.ssh/hit-problem-aws.pem; NAME=hit-problem
TYPE=${TYPE:-r7i.8xlarge}; MARKET=${MARKET:-spot}; DISK_GB=${DISK_GB:-600}
QUEUE=${QUEUE:-"76:35 68:31 72:33 88:41 84:39 86:40"}
JOBS=${JOBS:-2}; BUDGET_MB=${BUDGET_MB:-4096}; CKPT_EVERY=${CKPT_EVERY:-7200}; AUTO_STOP=${AUTO_STOP:-1}
aws() { command aws --profile "$PROFILE" --region "$REGION" "$@"; }
state() { [ -f "$CONF/state" ] && . "$CONF/state"; echo "${!1:-}"; }
ip() { state IP; }
SSH() { ssh -i "$KEY" -o StrictHostKeyChecking=accept-new -o ServerAliveInterval=30 "ubuntu@$(ip)" "$@"; }
need_instance() { [ -n "$(state ID)" ] || { echo "no instance (run: cloud/aws.sh launch)"; exit 1; }; }

userdata() {   # the first-boot script: settings, then user-data.sh
  local commit=${COMMIT:-$(git ls-remote https://github.com/Dcwahl/openproblems-work.git refs/heads/main | cut -f1)}
  echo '#!/bin/bash'; echo "cat > /etc/hitscan.env <<'ENV'"
  printf 'QUEUE="%s"\nJOBS=%s\nTHREADS=%s\nBUDGET_MB=%s\nCKPT_EVERY=%s\nPROGRESS=600\nAUTO_STOP=%s\nCOMMIT=%s\n' \
    "$QUEUE" "$JOBS" "${THREADS:-auto}" "$BUDGET_MB" "$CKPT_EVERY" "$AUTO_STOP" "$commit"
  echo ENV; cat "$HERE/user-data.sh"
}

cmd=${1:-help}; shift || true
case $cmd in
userdata) userdata ;;
login) command aws sso login --profile "$PROFILE" ;;
quota)
  for q in L-1216C47A:on-demand L-34B43A08:spot; do
    v=$(aws service-quotas get-service-quota --service-code ec2 --quota-code ${q%%:*} --query Quota.Value --output text)
    echo "${q##*:} vCPU limit for standard (A, C, D, H, I, M, R, T, Z) instances: $v"
  done ;;
price)
  t=${1:-$TYPE}
  aws ec2 describe-spot-price-history --instance-types "$t" --product-descriptions "Linux/UNIX" \
    --start-time "$(date -u +%FT%TZ)" --query 'SpotPriceHistory[].[AvailabilityZone,SpotPrice]' --output text | sort
  command aws --profile "$PROFILE" pricing get-products --region us-east-1 --service-code AmazonEC2 --filters \
    Type=TERM_MATCH,Field=instanceType,Value="$t" Type=TERM_MATCH,Field=location,Value="US East (N. Virginia)" \
    Type=TERM_MATCH,Field=operatingSystem,Value=Linux Type=TERM_MATCH,Field=tenancy,Value=Shared \
    Type=TERM_MATCH,Field=preInstalledSw,Value=NA Type=TERM_MATCH,Field=capacitystatus,Value=Used \
    --query 'PriceList[0]' --output text | python3 -c 'import json,sys; d=json.loads(sys.stdin.read()); \
print("on-demand $/h:", [p["pricePerUnit"]["USD"] for t in d["terms"]["OnDemand"].values() for p in t["priceDimensions"].values()][0])' ;;
launch)
  [ -z "$(state ID)" ] || { echo "an instance is already recorded in $CONF/state (terminate it first)"; exit 1; }
  if [ ! -f "$KEY" ]; then
    aws ec2 create-key-pair --key-name $NAME --key-type ed25519 --query KeyMaterial --output text > "$KEY"; chmod 600 "$KEY"
  fi
  SG=$(aws ec2 describe-security-groups --filters Name=group-name,Values=$NAME-ssh --query 'SecurityGroups[0].GroupId' --output text)
  if [ "$SG" = None ]; then
    SG=$(aws ec2 create-security-group --group-name $NAME-ssh --description "ssh to the hit-problem runner" --query GroupId --output text)
    aws ec2 authorize-security-group-ingress --group-id "$SG" --protocol tcp --port 22 --cidr 0.0.0.0/0 >/dev/null
  fi
  AMI=$(aws ssm get-parameter --name /aws/service/canonical/ubuntu/server/24.04/stable/current/amd64/hvm/ebs-gp3/ami-id --query Parameter.Value --output text)
  NCPU=$(aws ec2 describe-instance-types --instance-types "$TYPE" --query 'InstanceTypes[0].VCpuInfo.DefaultVCpus' --output text)
  UD=$CONF/user-data.sh; userdata > "$UD"
  MKT=(); [ "$MARKET" = spot ] && MKT=(--instance-market-options 'MarketType=spot,SpotOptions={SpotInstanceType=persistent,InstanceInterruptionBehavior=stop}')
  echo "launching $TYPE ($NCPU vCPU, $MARKET), disk $DISK_GB GB, queue [$QUEUE], $JOBS jobs x $THREADS threads, commit ${COMMIT:0:7}"
  ID=$(aws ec2 run-instances --image-id "$AMI" --instance-type "$TYPE" --key-name $NAME --security-group-ids "$SG" \
    --block-device-mappings "DeviceName=/dev/sda1,Ebs={VolumeSize=$DISK_GB,VolumeType=gp3,Iops=6000,Throughput=500,DeleteOnTermination=true}" \
    --instance-initiated-shutdown-behavior stop --metadata-options HttpTokens=required "${MKT[@]}" \
    --tag-specifications "ResourceType=instance,Tags=[{Key=Name,Value=$NAME}]" "ResourceType=volume,Tags=[{Key=Name,Value=$NAME}]" \
    --user-data "file://$UD" --query 'Instances[0].InstanceId' --output text)
  echo "ID=$ID" > "$CONF/state"
  aws ec2 wait instance-running --instance-ids "$ID"
  ALLOC=$(aws ec2 allocate-address --domain vpc --tag-specifications "ResourceType=elastic-ip,Tags=[{Key=Name,Value=$NAME}]" --query AllocationId --output text)
  aws ec2 associate-address --instance-id "$ID" --allocation-id "$ALLOC" >/dev/null
  IP=$(aws ec2 describe-addresses --allocation-ids "$ALLOC" --query 'Addresses[0].PublicIp' --output text)
  printf 'ID=%s\nALLOC=%s\nIP=%s\nTYPE=%s\n' "$ID" "$ALLOC" "$IP" "$TYPE" > "$CONF/state"
  echo "instance $ID at $IP; setup takes ~5 minutes (log: cloud/aws.sh ssh, then sudo tail /var/log/hit-setup.log)" ;;
status) need_instance; SSH 'bash ~/openproblems/hit-problem/cloud/status.sh' ;;
log) need_instance; SSH "tail -n ${2:-25} ~/hit/logs/scan6_$1.log" ;;
ssh) need_instance; SSH "$@" ;;
fetch)
  need_instance
  OUT=$HERE/../cloud-results; mkdir -p "$OUT"
  scp -i "$KEY" -q "ubuntu@$(ip):hit/results/*" "$OUT/"
  scp -i "$KEY" -q "ubuntu@$(ip):hit/queue.log" "ubuntu@$(ip):hit/logs/*" "$OUT/" || true
  for f in "$OUT"/6_*.json; do [ -e "$f" ] && cp "$f" "$HERE/../fast/inv/"; done
  ls -l "$OUT"; grep -h "NONZERO\|zero in the domain\|ONTO\|not onto" "$OUT"/pair_*.txt 2>/dev/null || true ;;
stop) need_instance; aws ec2 stop-instances --instance-ids "$(state ID)" --query 'StoppingInstances[0].CurrentState.Name' --output text ;;
start) need_instance; aws ec2 start-instances --instance-ids "$(state ID)" --query 'StartingInstances[0].CurrentState.Name' --output text ;;
resize)
  need_instance; ID=$(state ID); T=${1:?usage: resize TYPE}
  aws ec2 stop-instances --instance-ids "$ID" >/dev/null; aws ec2 wait instance-stopped --instance-ids "$ID"
  aws ec2 modify-instance-attribute --instance-id "$ID" --instance-type "{\"Value\": \"$T\"}"
  aws ec2 start-instances --instance-ids "$ID" >/dev/null; aws ec2 wait instance-running --instance-ids "$ID"
  sed -i.bak "s/^TYPE=.*/TYPE=$T/" "$CONF/state"; echo "now $T; the queue resumes from its checkpoints" ;;
migrate)
  need_instance; OLD=$(state ID); ALLOC=$(state ALLOC); T=${1:?usage: migrate TYPE}
  aws ec2 stop-instances --instance-ids "$OLD" >/dev/null; aws ec2 wait instance-stopped --instance-ids "$OLD"
  IMG=$(aws ec2 create-image --instance-id "$OLD" --name "$NAME-$(date +%Y%m%d-%H%M%S)" --query ImageId --output text)
  echo "imaging the disk as $IMG (can take an hour for a big disk)"
  until aws ec2 wait image-available --image-ids "$IMG" 2>/dev/null; do :; done
  SG=$(aws ec2 describe-security-groups --filters Name=group-name,Values=$NAME-ssh --query 'SecurityGroups[0].GroupId' --output text)
  MKT=(); [ "$MARKET" = spot ] && MKT=(--instance-market-options 'MarketType=spot,SpotOptions={SpotInstanceType=persistent,InstanceInterruptionBehavior=stop}')
  ID=$(aws ec2 run-instances --image-id "$IMG" --instance-type "$T" --key-name $NAME --security-group-ids "$SG" \
    --block-device-mappings "DeviceName=/dev/sda1,Ebs={VolumeSize=$DISK_GB,VolumeType=gp3,Iops=6000,Throughput=500,DeleteOnTermination=true}" \
    --instance-initiated-shutdown-behavior stop --metadata-options HttpTokens=required "${MKT[@]}" \
    --tag-specifications "ResourceType=instance,Tags=[{Key=Name,Value=$NAME}]" "ResourceType=volume,Tags=[{Key=Name,Value=$NAME}]" \
    --query 'Instances[0].InstanceId' --output text)
  aws ec2 wait instance-running --instance-ids "$ID"
  aws ec2 associate-address --instance-id "$ID" --allocation-id "$ALLOC" --allow-reassociation >/dev/null
  sed -i.bak -e "s/^ID=.*/ID=$ID/" -e "s/^TYPE=.*/TYPE=$T/" "$CONF/state"
  echo "now $ID ($T, $MARKET) at $(ip); the old instance $OLD is stopped. When the new one is running fine:"
  echo "  cloud/aws.sh cleanup $OLD $IMG   (terminates the old instance, cancels its spot request, deletes the image)" ;;
cleanup)
  OLD=${1:?usage: cleanup OLD_INSTANCE IMAGE}; IMG=${2:?}
  SIR=$(aws ec2 describe-instances --instance-ids "$OLD" --query 'Reservations[0].Instances[0].SpotInstanceRequestId' --output text)
  [ "$SIR" != None ] && aws ec2 cancel-spot-instance-requests --spot-instance-request-ids "$SIR" >/dev/null
  aws ec2 terminate-instances --instance-ids "$OLD" >/dev/null
  SNAPS=$(aws ec2 describe-images --image-ids "$IMG" --query 'Images[0].BlockDeviceMappings[].Ebs.SnapshotId' --output text)
  aws ec2 deregister-image --image-id "$IMG"
  for s in $SNAPS; do aws ec2 delete-snapshot --snapshot-id "$s"; done; echo "cleaned up $OLD and $IMG" ;;
terminate)
  need_instance; ID=$(state ID); ALLOC=$(state ALLOC)
  read -r -p "terminate $ID and delete its disk (fetch first!)? type yes: " a; [ "$a" = yes ] || exit 1
  SIR=$(aws ec2 describe-instances --instance-ids "$ID" --query 'Reservations[0].Instances[0].SpotInstanceRequestId' --output text)
  [ "$SIR" != None ] && aws ec2 cancel-spot-instance-requests --spot-instance-request-ids "$SIR" >/dev/null
  aws ec2 terminate-instances --instance-ids "$ID" >/dev/null; aws ec2 wait instance-terminated --instance-ids "$ID"
  [ -n "$ALLOC" ] && aws ec2 release-address --allocation-id "$ALLOC"
  mv "$CONF/state" "$CONF/state.terminated.$(date +%s)"; echo "terminated" ;;
*) sed -n '2,23p' "$0" ;;
esac
