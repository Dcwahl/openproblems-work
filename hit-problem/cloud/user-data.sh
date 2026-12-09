# First boot of the instance (cloud-init runs this as root). aws.sh launch puts /etc/hitscan.env in front of it:
# QUEUE, JOBS, THREADS, BUDGET_MB, CKPT_EVERY, PROGRESS, AUTO_STOP, COMMIT.
set -euxo pipefail
exec >> /var/log/hit-setup.log 2>&1
export DEBIAN_FRONTEND=noninteractive
apt-get update -q
apt-get install -y -q build-essential git python3
U=ubuntu; H=/home/$U
[ -d $H/openproblems ] || sudo -u $U git clone -q https://github.com/Dcwahl/openproblems-work.git $H/openproblems
. /etc/hitscan.env
[ -n "${COMMIT:-}" ] && sudo -u $U git -C $H/openproblems checkout -q "$COMMIT"
sudo -u $U mkdir -p $H/hit/logs $H/hit/ckpt $H/hit/state $H/hit/results
install -o $U -m 644 /etc/hitscan.env $H/hit/env
sudo -u $U python3 -c "import sys; sys.path.insert(0, '$H/openproblems/hit-problem/fast'); import chit"   # builds the engine
install -m 644 $H/openproblems/hit-problem/cloud/hitscan.service /etc/systemd/system/hitscan.service
systemctl daemon-reload
systemctl enable --now hitscan.service
echo "setup done $(date -u +%FT%TZ)"
