# 陶瓷测温片写标与复核

一张料带的每个位置对应一片测温片。测片从空签开始使用。标签的起始字节为 00。对业务可见的检次只取决于随片的一字节，测片位置、发件记录及回执均不随片交给复核台。每个检次都须在换台后可辨。物理图样由仪器决定。

从仓库根目录使用 Python 3。生产入口为 ceramic.station.Station 和 ceramic.bench.Bench。Station(contact).feed(chunk) 收一片 bytes，end() 表示本件结束，返回 FIRST、FINAL、BAD_FRAME 或 SEALED。end 后可继续 feed。坏件在任何检次都报 BAD_FRAME。可重新装夹同一片，写标台只从触点取得原签。触点提供 sense() 单字节读数及 pulse(mask) 置位操作。

Bench().inspect(contact, raw) 对一个只有 sense() 的读触点办理一次复核。raw 是有符号整数，返回 (stage, corrected)，阶段为 EMPTY、FIRST、FINAL。空签的 corrected 为 None。独立复核进程 python3 -B -m ceramic.cold 100 从标准输入每次读取一个实收标签字节，对每片在标准输出写一行含 stage 与 corrected 的 JSON。参数 100 是本批原计数。

例如发送 46 31 01 0f 后以 100 复核，应见 FIRST 和 85。随后发送 46 31 01 04 应见 FINAL 和 96。对同一片再次送合法件，应得到 SEALED。

运行 python3 -B incident.py 核对终检零偏为零的事故。python3 -B demo.py 在已初检片上送入高四位非零的坏件，再送合法终检件，打印实际回执、换台读值以及标签。运行清单 .pointwise-runtime.json 的 setup 是准备命令列表，verify 和 demo 分别给出整套回归与现场演示的命令参数。
