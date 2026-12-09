# Running the big scans on AWS

The six-variable scans still open (degrees 68, 72, 76, 84, 86, 88; see below for 78) need more memory and time than a
laptop or desktop. This folder runs them on one EC2 instance that sets itself up, works through a queue, survives being
stopped (checkpoints, `HIT_CKPT` in `fast/scan_fast.py`), and stops itself when done.

## What each degree decides

Every queue entry is `N:M`: scan degree `N` (the GL_6-invariants, `fast/inv/6_N.json`), then pair them with the Kameko
squares of the degree-`M` domain (`fast/sq0_pair.py 6 M`, with N = 2M + 6). A square of a kernel class of Tr_6 that pairs
nontrivially is a new nonzero kernel class in degree N, so Tr_6 is not injective there (`NONZERO` in the pairing).

| N:M | why |
|---|---|
| 86:40 | Phúc (arXiv:2612.04865) leaves degree 86 open; nonzero gives non-injectivity in every degree 23·2^s − 6 |
| 88:41 | same for 47·2^s − 6 |
| 68:31 | both degree-31 squares have zero transfer (`sq0_chain.py 6 31`), so any nonzero square is a kernel class |
| 72:33, 76:35, 84:39 | the chain checks leave all three open (Tr_6 kills the squares) |
| 78:36 | only the combination [1,1] is killed; 18.8M columns, out of reach for now (see the estimates) |

## Go-time (about 10 minutes of hands-on time)

```sh
cloud/aws.sh login            # browser sign-in (AWS IAM Identity Center); PROFILE comes from ~/.hit-cloud/config
cloud/aws.sh quota            # vCPU limits; a new account may allow fewer than the 32 needed: request more (below)
cloud/aws.sh price            # spot prices per zone, and the on-demand price
cloud/aws.sh launch           # spot r7i.8xlarge (32 vCPU, 256 GiB), 600 GB disk, queue 76 68 72 88 84 86
cloud/aws.sh status           # any time: memory, each degree's stage and progress, results so far
cloud/aws.sh fetch            # results to cloud-results/ (and the invariants to fast/inv/)
cloud/aws.sh terminate        # when everything is fetched
```

Raising the quota (once; AWS answers in minutes to a day):
`aws service-quotas request-service-quota-increase --service-code ec2 --quota-code L-34B43A08 --desired-value 64`
(spot; `L-1216C47A` for on-demand).

Settings are environment variables (see the top of `aws.sh`), e.g. `MARKET=ondemand TYPE=r7i.16xlarge cloud/aws.sh launch`.
If a degree needs more memory than the machine has, the kernel kills it, it is retried alone (other jobs wait), and
after three failures it is marked failed; `cloud/aws.sh migrate r7i.16xlarge` (or `resize` for on-demand) moves the
disk, checkpoints included, to a bigger machine, and the queue continues where it was.

## Estimates (rough: a factor of 3 either way)

Measured on a laptop (7 threads): degree 61 (2.82M columns) ends with 160M stored entries in 6 minutes; degree 68
(5.07M columns) had 1.56B entries (6.4 GB) at 92.5% of its slowest stage after 3 hours. Fill-in grows about like
columns^3.9 between them and time like entries^1.5; extrapolating, with one job of 16 threads on the cloud machine:

| degree | columns | stored entries | memory | hours |
|---|---|---|---|---|
| 76 | 4.54M | ~1B | ~5 GB | ~1–2 |
| 68 | 5.07M | ~1.6B | ~7 GB | ~2–3 |
| 72 | 6.65M | ~4.6B | ~20 GB | ~10 |
| 84 | 7.30M | ~6.6B | ~30 GB | ~20 |
| 88 | 7.49M | ~7.3B | ~30 GB | ~25 |
| 86 | 11.08M | ~34B | ~140 GB | ~200 (8 days) |
| 78 | 18.8M | ~260B | ~1 TB | out of reach |

The queue runs the small ones first, so the first few hours (76 and 68, a few dollars) recalibrate everything else
before the expensive part. Cost on r7i.8xlarge in us-east-1: on-demand about $2.12/hour, spot usually much less
(`aws.sh price`); about 10 days for the whole queue is roughly $500 on-demand, plus about $3/day of disk. Degree 86
dominates; drop it from QUEUE for a run of about two days.
