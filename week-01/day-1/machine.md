# Machine Information

## Environment
- Host OS: macOS
- Virtualization: Multipass
- Guest OS: Ubuntu 24.04.5 LTS
- Architecture: aarch64 (ARM64)

## Hardware Resources
- CPU Cores: 2
- Total RAM: 3.8 GiB
- Total Disk: 24 GB
- Used Disk: 3.8 GB
- Available Disk: 20 GB
- Disk Usage: 17%
- Swap: 0 GB

## Commands Used
- nproc
- free -h
- lsb_release -a
- df -h /
- uname -m

## Interesting Observation
I was surprised that my Ubuntu virtual machine uses ARM64 architecture and has only 2 CPU cores and 3.8 GiB of RAM. It runs inside macOS using Multipass.