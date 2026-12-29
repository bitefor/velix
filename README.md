
<p align="center">
  <img src="assets/readme/hero-header.png" width="100%" alt="VELIX">
</p>

<p align="center">
  <img src="assets/velix-logo.svg" width="220" alt="VELIX">
</p>

<p align="center">
  <strong>XR1710G 的第三方固件。</strong><br>
  Wi‑Fi 7 · 设备识别 · 流量统计 · 广告拦截 · NAS 协同
</p>

<p align="center">
  <a href="https://github.com/bitefor/velix/releases/latest">
    <img src="https://img.shields.io/github/v/release/bitefor/velix?style=flat-square&label=latest&color=0d9488" alt="Latest release">
  </a>
  <a href="https://github.com/bitefor/velix/releases/latest">
    <img src="https://img.shields.io/badge/XR1710G-Wi--Fi%207%20BE19000-111827?style=flat-square" alt="XR1710G Wi-Fi 7 BE19000">
  </a>
  <img src="https://img.shields.io/badge/Linux-6.18.68-374151?style=flat-square" alt="Linux 6.18.68">
  <img src="https://img.shields.io/badge/双-10GbE-f97316?style=flat-square" alt="双 10GbE">
</p>

<p align="center">
  <a href="https://github.com/bitefor/velix/releases/download/v1306h211/xr1710g-velix-v1306h211.itb">
    <img src="assets/readme/btn-download.svg?v=v1306h211-64fa4c6e" height="42" alt="下载 v1306h211">
  </a>
  &nbsp;&nbsp;
  <a href="https://github.com/bitefor/velix/releases/tag/v1306h211">
    <img src="assets/readme/btn-release.svg" height="42" alt="版本说明">
  </a>
</p>

<p align="center">
  <sub>
    <a href="#overview">仪表板</a> · <a href="#ip">IP 连接</a> · <a href="#wifi">Wi‑Fi</a> ·
    <a href="#traffic">流量</a> · <a href="#security">安全</a> · <a href="#proxy">代理与 VPN</a> ·
    <a href="#features">全部功能</a> · <a href="#download">下载</a>
  </sub>
</p>

<p align="center">
  <img src="assets/readme/dashboard-real-dark.jpg" width="100%" alt="VELIX 仪表板真实运行截图（深色，已脱敏）">
</p>

<p align="center"><sub>真实运行页面截图，IP / SSID / 设备名已打码。下同。</sub></p>

---

<a name="overview"></a>
## 仪表板

一块页面看完：能力状态（2.4 / 5 / 6 GHz、MLO、IoT、Mesh）、以太网接口、互联网状态、健康评估、CPU 与内存、温度、灯效、网络拓扑、应用与设备排行、网络流量。卡片可点开浮窗看详情。数据走单条 WebSocket 订阅，页面不可见时暂停，不做额外轮询。深色 / 浅色双模式。

| | |
|---|---|
| **硬件** | Gemtek XR1710G · Airoha AN7581 四核 · MediaTek MT7996 |
| **无线** | Wi‑Fi 7 三频 BE19000 · 2.4 / 5 / 6 GHz · 160 / 320 MHz · MLO |
| **有线** | 双 10GbE + 双 1GbE |
| **内存 / 存储** | 2 GiB RAM · 512 MiB SPI‑NAND |
| **系统** | VELIX · Linux 6.18.68 |

设备识别库：3,558 条型号、6,214 条别名、351 个品牌。结合 DHCP、mDNS、UPnP 给每台设备标品牌和型号，并显示识别依据和置信度。图标可按设备指定，也可上传自定义图标。

<p align="center">
  <img src="assets/readme/dashboard-real-day.jpg" width="100%" alt="VELIX 仪表板真实运行截图（浅色，已脱敏）">
</p>

<p align="center">
  <img src="assets/readme/dashboard-real-mid.jpg" width="100%" alt="仪表板：CPU、内存、温度、灯效、拓扑（真实截图，已脱敏）">
</p>

<p align="center">
  <img src="assets/readme/dashboard-real-bottom.jpg" width="100%" alt="仪表板：应用排行、设备排行、网络流量（真实截图，已脱敏）">
</p>

<a name="ip"></a>
## IP 连接弹窗

点仪表板互联网卡片里的地球，弹出世界地图，画出当前链路：本地 IP 在哪、经不经中转、出口在哪。

- 直连：单点。节点直连：一条弧线。中转：多段曲线，每段标延迟
- 显示本地 IP、出口 IP、连接类型（全局 / 规则）、代理与直连流量、DNS
- 探测不到出口时显示「出口未知」，不拿本地 IP 冒充
- IP 可一键打码，截图发群里不用手动涂
- 打开弹窗时才探测并缓存，没有常驻轮询
- 手机上是底部抽屉，链路纵向排，按钮不小于 44px

> 待补真实截图：IP 连接弹窗（功能已上线，补图时同样脱敏）。

<p align="center">
  <img src="assets/readme/dashboard-real-popup.jpg" width="100%" alt="仪表板互联网状态浮窗（真实截图，已脱敏）">
</p>

<a name="wifi"></a>
## Wi‑Fi 与空间感知

2.4 / 5 / 6 GHz 三频，Smart Connect 合并 SSID，支持 MLO、访客网络、WPS、无线桥接 / 中继、漫游阻断。导入户型图后拿手机走一圈，生成覆盖热力图，弱覆盖位置直接标在图上。

空间活动、Mesh 漫游、信道体检用同一套本地数据。频谱（T1）只在手动点击时短时采集，FFT 和瀑布图在浏览器里算。空间分析只读，不保存原始 CSI/IQ，不识别人员，不自动改射频参数。

StarsMesh / AiMesh 组网：节点添加、回传状态、漫游记录、子节点固件升级与回退。

<p align="center">
  <img src="assets/readme/dashboard-real-wifi.jpg" width="360" alt="仪表板能力状态卡：2.4/5/6G、MLO、IoT、Mesh（真实截图，已脱敏）">
</p>

<p align="center">
  <img src="assets/readme/dashboard-real-starsmesh.jpg" width="100%" alt="仪表板 Stars-Mesh 卡片（真实截图，已脱敏）">
</p>

> 待补真实截图：Wi‑Fi 设置、空间感知、StarsMesh 独立页（上图为仪表板卡片）。

## 三个拓扑图

三个图分工不同，不是同一张图放大缩小。

| 视图 | 用途 |
|---|---|
| **仪表板拓扑卡** | 看状态。节点聚合，异常的先露出来 |
| **拓扑详情弹窗** | 排查。完整树，可过滤、搜索，点节点看详情和路径 |
| **StarsMesh 拓扑** | 看 Mesh。回传链路质量、信道频宽、漫游记录、节点固件版本 |

实线是有线，虚线是 Wi‑Fi；线宽是速率档，颜色是质量。数据复用仪表板订阅，不新增请求。仪表板拓扑卡见上方真实截图。

<p align="center">
  <img src="assets/readme/dashboard-real-topology.jpg" width="100%" alt="仪表板网络拓扑卡（真实截图，已脱敏）">
</p>

> 待补真实截图：拓扑详情弹窗、StarsMesh 拓扑（上图为仪表板拓扑卡）。

<a name="traffic"></a>
## 流量管家与 QoS

流量管家（一般设置菜单）：实时速率、设备与应用排行、近 24 小时与历史趋势、深洞察明细。仪表板底部也有应用 / 设备排行和网络流量图，见上方真实截图。

QoS：带宽限制、流量限速、游戏优先、SQM。游戏加速含 Game加速入口。

<p align="center">
  <img src="assets/readme/dashboard-real-traffic.jpg" width="100%" alt="仪表板应用与设备排行（真实截图，已脱敏）">
</p>

> 待补真实截图：流量管家独立页、QoS 页（上图为仪表板排行卡）。

## 双 WAN 与 IPv6

WAN2 可指定到 10G 或 1G LAN 口，支持 DHCP、静态 IP、PPPoE。故障转移和负载均衡二选一，权重和当前生效线路在页面上标明。关掉双 WAN 后端口和防火墙规则自动还原。

IPv6 支持上游 /62、/60、/56 前缀委派，含 LAN 前缀计算、relay/PD 自愈、RA 检查。改关键端口后 180 秒内要确认，没确认自动回滚，避免把自己锁在外面。

DDNS、端口转发、DMZ、UPnP、静态路由、端口触发、NAT 穿透、IPTV、USB Modem、交换机控制、多子网、VLAN / SDN 网络分段都在专业设置里。

<p align="center">
  <img src="assets/readme/dashboard-real-ports.jpg" width="100%" alt="仪表板以太网接口、互联网状态、健康评估（真实截图，已脱敏）">
</p>

> 待补真实截图：双 WAN、IPv6、VLAN 设置页（上图为仪表板接口卡）。

<a name="security"></a>
## 安全防护

- KaelWard 广告拦截：双引擎、订阅列表、例外规则、拦截统计与原因查询
- 入侵防护（IPS）、恶意站点拦截、感染设备拦截、家庭防护总览
- 防火墙、URL / 关键词过滤、DNS 过滤、IPv6 防火墙
- 家长控制、家庭策略、儿童上网时段与时长配额、IoT 设备管理
- Let's Encrypt 证书、账号与角色权限、登录保护

> 待补真实截图：广告拦截、安全防护页。

<a name="proxy"></a>
## 代理与 VPN

代理走本机 OpenClash，订阅、节点、规则、连接都在页面里管，附 Zashboard 和 MetaCubeXD 入口。另有 Honk 核心、分流绕行、DPI 应用识别。

VPN：WireGuard、OpenVPN、IPsec、PPTP 服务端与客户端，VPN Fusion 按设备分流，Instant Guard 一键组网，ZeroTier、Tor、SD‑WAN。

机器性能不够时，可把代理核心、DNS、广告过滤挪到 NAS 上跑（NAS Hub）。路由器只留 NAT、Wi‑Fi、Mesh、防火墙。NAS 掉线自动切回本机，不影响上网。配对用一次性 Token，管理界面只允许 LAN/VPN 访问。

> 待补真实截图：OpenClash、NAS Hub 页。

## AI 操作台

用一句话描述要改的设置，AI 读本地状态，生成操作单预览。确认后才执行，执行后可回滚。

本地索引覆盖全部页面和设置项，不用记菜单位置。设备识别也可让 AI 辅助判断品牌型号。云端不可用时退回本地规则结果，不报错卡死。使用云端端点时，发送内容以页面明示为准。

> 待补真实截图：AI 操作台。

## 扩展与工具

网络唤醒（WOL）；强制门户（Captive Portal）。

插件中心、终端、NPU 工具、网速测试、系统信息、日志与诊断、定时任务、RGB 灯效、快捷方式、配置同步、使用报告。

> 待补真实截图：软件中心页。

<a name="features"></a>
## 全部功能

<details open>
<summary><strong>网络与无线</strong></summary>

<br>

- Wi‑Fi 7 三频、MLO、Smart Connect、160/320 MHz、访客网络、WPS、无线桥接 / 中继
- StarsMesh / AiMesh 组网、漫游、回传状态、子节点固件升级
- 双 WAN：故障转移 / 负载均衡；PPPoE、静态 IP、DHCP
- IPv6 前缀委派、relay、RA 检查；DDNS、端口转发、DMZ、UPnP、静态路由、端口触发
- VLAN / SDN 网络分段、多子网、交换机控制、IPTV、USB Modem
- 家长控制、家庭策略、上网时段与时长配额、IoT 管理

</details>

<details>
<summary><strong>可视化与统计</strong></summary>

<br>

- 仪表板：能力状态、接口、互联网、健康评估、CPU、内存、温度、灯效
- IP 连接弹窗：世界地图、链路曲线、分段延迟
- 三个拓扑图：仪表板卡、详情弹窗、StarsMesh
- 流量管家：实时速率、设备与应用排行、历史趋势、深洞察
- 空间感知：覆盖热力图、空间活动、信道体检、频谱
- 设备识别与图标管理；深色 / 浅色双模式；移动端适配

</details>

<details>
<summary><strong>安全与代理</strong></summary>

<br>

- KaelWard 广告拦截：双引擎、订阅列表、例外规则、拦截统计
- 入侵防护、恶意站点、感染设备拦截、DNS 过滤、防火墙、URL / 关键词过滤
- OpenClash / Honk 代理、分流绕行、DPI；WireGuard、OpenVPN、IPsec、PPTP
- VPN Fusion、Instant Guard、ZeroTier、Tor、SD‑WAN
- Let's Encrypt、账号与角色权限

</details>

<details>
<summary><strong>系统与扩展</strong></summary>

<br>

- AI 操作台、AI 设备识别
- NAS Hub 协同与自动回退；WOL、强制门户
- 插件中心、终端、NPU 工具、测速、日志诊断、定时任务、RGB 灯效、配置同步
- 在线 OTA、整包升级、配置备份与回滚
- WebSocket 单订阅更新，页面隐藏时暂停

</details>

```mermaid
flowchart LR
  A[互联网] --> B[XR1710G · VELIX]
  B --> C[Wi-Fi 7 三频]
  B --> D[双 10GbE]
  B --> E[StarsMesh]
  B -. 可选协同 .-> F[NAS]
```

---

<a name="download"></a>
## 下载

<p align="center">
  <sub>v1306h211 · XR1710G 整包 · 75.2 MiB · Linux 6.18.68</sub>
</p>

<p align="center">
  <a href="https://github.com/bitefor/velix/releases/download/v1306h211/xr1710g-velix-v1306h211.itb">
    <img src="assets/readme/btn-download.svg?v=v1306h211-64fa4c6e" height="42" alt="下载 v1306h211">
  </a>
  &nbsp;&nbsp;
  <a href="https://github.com/bitefor/velix/releases/tag/v1306h211">
    <img src="assets/readme/btn-release.svg" height="42" alt="版本说明">
  </a>
</p>

<details>
<summary><strong>校验与升级说明</strong></summary>

<br>

**文件** `xr1710g-velix-v1306h211.itb`（78,844,515 B）

**SHA‑256**

```text
c81c1ac5d35f7b12d22ffdf0c634ff5b297f14d273cde9e1947a0de5fcdb1793
```

**升级**

- v1306h107 及以上：在线 OTA，或在「固件升级」页手动上传整包，保留配置。
- 升级前先备份配置。回退用上一版已验证整包。
- 首次使用立即改管理员密码和 Wi‑Fi 密码。

</details>

<br>

<p align="center">
  <sub>仅适用于 XR1710G。刷机有风险，先备份，核对校验值再刷。</sub>
</p>

