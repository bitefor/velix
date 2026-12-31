
<p align="center">
  <img src="assets/readme/hero-header.png" width="100%" alt="VELIX">
</p>

<p align="center">
  <img src="assets/velix-logo.svg" width="220" alt="VELIX">
</p>

<p align="center">
  <strong>XR1710G 的第三方固件。</strong><br>
  Wi‑Fi 7 · 设备识别 · 流量统计 · 广告拦截 · NAS 协同 · 安卓 App
</p>

<p align="center">
  <a href="https://github.com/bitefor/velix/releases/latest">
    <img src="https://img.shields.io/github/v/release/bitefor/velix?style=flat-square&label=latest&color=0d9488" alt="Latest release">
  </a>
  <a href="https://github.com/bitefor/velix/releases/latest">
    <img src="https://img.shields.io/badge/XR1710G-Wi--Fi%207%20BE19000-111827?style=flat-square" alt="XR1710G Wi-Fi 7 BE19000">
  </a>
  <img src="https://img.shields.io/badge/Linux-6.18.71-374151?style=flat-square" alt="Linux 6.18.71">
  <img src="https://img.shields.io/badge/双-10GbE-f97316?style=flat-square" alt="双 10GbE">
</p>

<p align="center">
  <a href="https://github.com/bitefor/velix/releases/download/v1306h227/xr1710g-velix-v1306h227.itb">
    <img src="assets/readme/btn-download.svg?v=v1306h227-67a1dbbf" height="42" alt="下载 v1306h227">
  </a>
  &nbsp;&nbsp;
  <a href="https://github.com/bitefor/velix/releases/tag/v1306h227">
    <img src="assets/readme/btn-release.svg" height="42" alt="版本说明">
  </a>
</p>

<p align="center">
  <sub>
    <a href="#overview">仪表板</a> · <a href="#ip">IP 连接</a> · <a href="#wifi">Wi‑Fi</a> ·
    <a href="#traffic">流量</a> · <a href="#security">安全</a> · <a href="#proxy">代理与 VPN</a> ·
    <a href="#app">安卓 App</a> · <a href="#nashub">飞牛 NAS</a> ·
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
| **系统** | VELIX · Linux 6.18.71 |

设备识别与图标库：1,253 个品牌、25,599 个型号、23 个设备类型，支持中文品牌名/别名与 Windows、iOS、Linux、鸿蒙等系统检索。结合 DHCP、mDNS、UPnP、LLDP 与本地指纹给每台设备标品牌和型号，并显示识别依据和置信度。真机图标按设备类型分包、按需下载（不占固件体积），也可为单台设备指定或上传自定义图标。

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

<a name="kernel"></a>
## 内核与系统底座

当前版本升级到 **Linux 6.18.71**（OpenWrt SNAPSHOT r39898 基线）：内核、backports 7.2（`cfg80211` / `mac80211` / `compat`）、`mt76`（T1/NPU 与回退模块）、`gpio-button-hotplug`、`nft_fullcone` 全量重编；合入上游 DSA ageing time 修复（`c8cda1bec9`），NPU/PPE 保持原厂 `0.1111` 的 init/stop/SER/queue/DMA/IRQ 生命周期语义。用户态同步对齐：netifd `58202c3`、ucode 20261009、libubox / libubus、wpad-mesh-openssl 2026.12.03、uhttpd-mod-ucode 2026.11.05。

- APK 数据库、包清单与 161 个 kmod 元数据同步迁移到 6.18.71；软件中心、Honk、OpenClash、PassWall 按运行时 `uname -r` 动态适配
- `firewall4` 合并上游 2026.12.29 版本，默认加入 IPv6 ping 超限 DROP 规则，并修复 DSA conduit 递归
- 系统身份统一为 `Velix XR1710G`：`ubus call system board`、`/etc/os-release`、UPnP 广播与第三方 OpenWrt 管理 App 均显示 VELIX 信息，不再显示 ASUSWRT-Merlin
- 系统信息页显示真实固件构建号与 U-Boot 版本；诊断包改名 `velix-diag.tar.gz`
- 健康报告新增网络延迟、外网暴露检测、SSH 安全与增强 NAT 检测，打开时复用诊断缓存，不新增轮询

<a name="app"></a>
## 安卓管理 App

随 Release 提供 `VELIX-router-1.7.2-dev.apk`（开发测试版，包名 `com.velix.router`）。

- 原生连接页：输入地址或自动探测网关，固件身份签名验证通过后才进入登录页；旧固件缺少身份接口时明确提示升级
- 固件内置身份接口 `GET /cgi-bin/velix-app-identity?nonce=<64位十六进制>`：RSA-SHA256 签名挑战载荷，协议 `velix.router.identity.v1`，仅允许 GET/HEAD，返回 `application/vnd.velix.identity+text`
- 登录使用一次性 nonce + `SHA-256(user:nonce:password:cnonce)` 摘要，密码不写入偏好设置；写操作由原生桥附加会话 Cookie 与双 CSRF 令牌
- 底部导航：总览 / 网络 / 在线终端 / 流量 / 无线 / 安全 / 系统 / 工具；24 个分组、111 个真实固件页面入口可搜索
- 36 点本地历史、Chart.js 曲线、明暗主题、卡片透明度、IndexedDB 流量历史、离线 OUI 库；复杂硬件配置交由已验证 origin 的固件页面执行
- 前端静态资源全部本地打包，不依赖外网 CDN

> 当前 APK 与固件身份密钥均为开发测试用途，仅用于内部测试；量产需替换为每台设备独立的工厂证书/密钥。测试版需要 v1306h227 或更新固件。下载见下方「下载」章节。

<a name="nashub"></a>
## 飞牛 NAS 插件（VelixNasHub）

飞牛 fnOS 侧的路由器协同与外设编排中心，随 Release 提供 `VelixNasHub.fpk`（v2.0.1，需要 fnOS ≥ 1.1.3100 与 `python312`）。**可选组件，按需下载使用；不安装不影响路由器功能。**

- 一键配对 Velix 路由器，把 DNS、测速、AI、自动化、观测、MQTT、TLS、备份、日志/NetFlow 等重负载留在 NAS 上，不增加路由器常驻轮询；路由器保留直连回退
- Liquid Glass 风格界面，应用图标、页面 Logo、favicon 与字标统一为路由器侧 VELIX 品牌资产
- 容器模板：Unbound + AdGuard 递归 DNS、LibreSpeed + Speedtest Tracker、Open WebUI + Ollama、Home Assistant + n8n/Node-RED、Gatus / SmokePing、Mosquitto（强制密码文件）、Caddy / step-ca、Restic REST、syslog / NetFlow 收集器、NAS 静态规则包、固定快照 APK 镜像源
- 外设目录另含 Uptime Kuma、Netdata、Gotify、Homepage、Mihomo、Vaultwarden、Jellyfin、OpenList、Syncthing、qBittorrent 等
- 默认不启动重容器，所有模板通过 Compose 安全校验；不改动路由器 Wi‑Fi、管理员账号与 Mesh 默认设计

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
- 设备图标管理：1,253 个品牌、25,599 个型号、23 个设备类型；真机图标包按需下载、自定义上传与自动匹配
- 设备识别（DHCP / mDNS / UPnP / LLDP / 指纹）；深色 / 浅色双模式；移动端适配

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
- 安卓管理 App（开发测试版）与固件签名身份接口；飞牛 fnOS 插件 VelixNasHub（可选，按需下载使用）
- Linux 6.18.71 内核；系统身份 Velix XR1710G；健康报告新增延迟、外网暴露、SSH 安全与 NAT 检测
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
  <sub>v1306h227 · XR1710G 整包 · 73.5 MiB · Linux 6.18.71</sub>
</p>

<p align="center">
  <a href="https://github.com/bitefor/velix/releases/download/v1306h227/xr1710g-velix-v1306h227.itb">
    <img src="assets/readme/btn-download.svg?v=v1306h227-67a1dbbf" height="42" alt="下载 v1306h227">
  </a>
  &nbsp;&nbsp;
  <a href="https://github.com/bitefor/velix/releases/tag/v1306h227">
    <img src="assets/readme/btn-release.svg" height="42" alt="版本说明">
  </a>
</p>

<details>
<summary><strong>校验与升级说明</strong></summary>

<br>

**文件** `xr1710g-velix-v1306h227.itb`（77,034,083 B）

**SHA‑256**

```text
453f652355663e8ffe7cc146c3095170276c54304ecd951ab7554e3d5632b4a3
```

**升级**

- v1306h107 及以上：在线 OTA（`ota/latest.json` 已同步到 v1306h227 并附 Ed25519 签名），或在「固件升级」页手动上传整包，保留配置。
- v1306h168 用户可直接通过在线 OTA 升级到 v1306h227。
- 升级前先备份配置。回退请使用上一已验证整包；内核与模块必须与固件配套，不能单独回退。
- 首次使用立即改管理员密码和 Wi‑Fi 密码。

</details>

**同版本可选组件**

| 组件 | 文件 | 大小 | SHA‑256 |
|---|---|---|---|
| 安卓版路由器管理 App（开发测试版） | [`VELIX-router-1.7.2-dev.apk`](https://github.com/bitefor/velix/releases/download/v1306h227/VELIX-router-1.7.2-dev.apk) | 42,509,908 B | `f8e0df018a1c7d9313ff33134c49917e341b776035c19a444a488e18fa895800` |
| 飞牛 fnOS 插件（可选，按需下载使用） | [`VelixNasHub.fpk`](https://github.com/bitefor/velix/releases/download/v1306h227/VelixNasHub.fpk) | 216,653 B | `d0f0e64dd8b90d5629fd231ff39cb093f0e77063f7639706f8e7ad9026574585` |

<br>

<p align="center">
  <sub>仅适用于 XR1710G。刷机有风险，先备份，核对校验值再刷。</sub>
</p>

