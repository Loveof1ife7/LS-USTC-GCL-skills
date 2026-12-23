# login01 登录与 Slurm 规则

## SSH 私钥

登录地址为 `ba24001043@210.45.73.118:22`，远程主目录为 `/public/home/ba24001043`。在本地 WSL 中操作。

- 私钥每 12 小时更新一次。优先使用用户本次指定的文件。未指定时，在 `/home/lqb7/.ssh/` 中按修改时间查找最新的 `210.45.73.118_*_rsa.txt` 或 `210.45.73.118_*_rsa`。修改时间只用于筛选，实际有效性通过 SSH 验证。
- Windows 路径 `\\wsl.localhost\Ubuntu\home\lqb7\.ssh\文件名` 对应 `/home/lqb7/.ssh/文件名`。仅使用文件路径，不输出私钥内容。对选定的本人私钥使用 `chmod 600`。
- 找不到密钥、已知签发时间超过 12 小时或公钥认证失败时，提示用户更新并提供新路径，等待后再连接。网络超时或主机指纹错误需单独排查。

在本地 Bash 中将 `login01_key` 设为选定文件的实际绝对路径，再验证登录。后续 SSH、SCP、SFTP 沿用同一组选项和目标，避免旧别名引用过期密钥。

```bash
login01_host=ba24001043@210.45.73.118
login01_options=(-F /dev/null -i "${login01_key:?请先指定私钥路径}" -o IdentitiesOnly=yes
                 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=10)
ssh "${login01_options[@]}" "$login01_host" 'hostname; id -un; pwd'
```

## Slurm 资源

登录节点 `login01` 用于文件管理、资源查询和作业管理。在分配到的计算节点运行计算任务。2026-12-23 查到作业账户为 `youchengcai`，分区配置如下，使用时核对实时信息。

| 分区 | 计算节点 | 配置 |
| --- | --- | --- |
| `GPU_A800_2`（默认） | `gnode3` | 2 × A800 80 GB |
| `GPU_A800_8` | `gnode2` | 8 × A800 80 GB |
| `GPU_H800_8` | `gnode1` | 8 × H800 |
| `CPU` | `cnode[1-3]` | 每节点 64 核 |

查询空闲设备时，通过上述 SSH 连接在远端执行以下命令。

```bash
date '+%F %T %Z'
sinfo -N -o '%N|%P|%T|%G|%C'
scontrol -o show node
```

逐节点用 `CfgTRES` 中的 `gres/gpu` 总量减去 `AllocTRES` 中的已分配量。已配置 GPU 且分配列表无 GPU 项时按已分配 0 张计算。`MIXED` 只表示部分资源已分配。结合节点状态、预留、空闲 CPU 和主机内存判断能否调度。汇报查询时间、分区、节点、空闲卡数和总卡数。

按任务选择分区及资源。用 `squeue -u "$USER"` 在远端查看自己的队列，用 `sacct -j 作业ID` 核对作业结果。密钥更新后重连，先核对已提交作业的状态。
