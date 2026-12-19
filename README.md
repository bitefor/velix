<div align="center">

<img src="assets/velix-logo.svg" width="220" alt="VELIX">

### 为 XR1710G 打造的本地优先网络固件

连接、Wi‑Fi、设备、安全与自动化，集中在一个清晰、快速的控制台。<br>
重要状态一眼可见，常用设置更可靠，复杂能力按需展开。

<p>
  <img alt="firmware" src="https://img.shields.io/badge/FIRMWARE-v1306h155-3ee6c2?style=flat-square&labelColor=0b1220">
  <img alt="device" src="https://img.shields.io/badge/DEVICE-XR1710G-6ea8ff?style=flat-square&labelColor=0b1220">
  <img alt="wifi" src="https://img.shields.io/badge/WI--FI_7-TRI--BAND-8bf0a9?style=flat-square&labelColor=0b1220">
</p>

<a href="https://github.com/bitefor/velix/releases/latest/download/xr1710g-velix-v1306h155.itb">
  <img alt="Download firmware" src="https://img.shields.io/badge/DOWNLOAD-.ITB-3ee6c2?style=for-the-badge&labelColor=0b1220">
</a>

</div>

---

## 设计原则

- **本地优先**：AI、设备识别与空间分析优先在本机完成，不默认启用云端遥测。
- **状态透明**：线路、端口、终端、信号、空间活动与系统负载都有明确来源和更新时间。
- **可控可回退**：关键网络变更需要确认，异常时自动回退；空间分析只读，不自动修改 Wi‑Fi、射频或回程。
- **轻快稳定**：页面资源按需加载，交互路径更短，常用功能不依赖重复轮询。

## 连接

### 双线路

- 支持**故障转移**与**多连接叠加（负载均衡）**，WAN2 可使用 10G 或 1G LAN 口。
- WAN2 支持自动获取（DHCP）、静态 IP 与 PPPoE，应用前校验地址、子网冲突与必填项。
- 关闭双线路后自动恢复 LAN 端口与防火墙设置，不影响 WAN1 主线路。
- 多连接叠加适用于多个设备或多个连接同时上网；单条连接仍使用单个 WAN。

### IPv6 与 WAN

- 自动承接上游 `/62`、`/60`、`/56` 前缀委派，支持 LAN 前缀计算、relay/PD 自愈与 RA 自检。
- WAN 健康探测支持丢包、时延、抖动与 DNS 检查，异常时按策略切换或回速。
- 可配置 WAN1 物理端口；更换端口前会提示保留确认，避免管理连接意外中断。

### Wi‑Fi 7 与 Mesh

- 2.4G / 5G / 6G 三频 Wi‑Fi 7，支持 160/320 MHz、MLO 与 Smart Connect。
- 按地区约束频道与频宽；DFS 信道显示等待提示与 CAC 说明。
- Mesh 回程与节点配置自动同步，支持节点状态、回程质量和漫游分析。

## Wi‑Fi 空间洞察

### 户型与覆盖

- **户型工作室**：导入户型图或使用户型模板，绘制房间和墙体、拖动顶点、校准比例、旋转、撤销重做及导入/导出 JSON。
- **覆盖热力图**：按位置采样 RSSI/ACK，定位弱覆盖点，并比较 2.4G / 5G / 6G 覆盖差异。
- 覆盖热力图与空间活动图共用同一份户型数据。

### 空间活动与识别

- **空间活动图**：按房间显示今日与近 7 天活动强度，点击房间即可查看面积、活动时长与当前置信度。
- **开始识别**：三步完成“选户型 → 让家里先安静 30 秒 → 在地图上逐个点房间、每个房间自然走 20 秒”。
- 房间状态明确显示“未校准 / 校准中 / 可用 / 需要重新训练”，完成后一键“开始识别并保存”。
- 默认界面只保留必要步骤；阈值、采样间隔、录制回放、STFT、JSONL 与混淆矩阵收进“高级 / 诊断”。
- **本地遥测**：显示采样次数、单次耗时、AP 查询、关联终端、平均 RSSI 与当前房间，仅在本机显示，不上传云端。
- 支持按需手动频谱体检与优化前后对比，不启用后台持续频谱采集。
- 所有空间分析均为只读，不保存原始 CSI/IQ 或人员身份，也不会自动修改 Wi‑Fi、射频或回程配置。

## 设备、流量与拓扑

- **设备识别**：本地设备识别库覆盖手机、电脑、电视、穿戴设备、打印机、NAS 与智能家居等类别，展示品牌、系列或精确型号、识别依据与置信度。
- AI 辅助识别按需启用；AI 不可用时保留本地规则结果。
- **实时流量**：按设备、应用、域名查看实时速率、活跃连接与历史趋势。
- **网络拓扑**：从 WAN 到 Mesh 节点和终端的统一视图；点击设备打开详情，查看地址、信号、连接方式与在线记录。

## 安全与 DNS

- **广告与跟踪拦截**：大规模规则库、CNAME 追踪、规则抵消、按设备策略与 AI 规则学习。
- **防火墙**：DoS 防护、IPv6 防火墙、端口转发、DMZ 与 NAT 设置；关键规则重启后保持。
- **安全防护**：入侵防护、恶意站点与感染设备阻断；异常时自动降级，优先保证网络可用。

## OpenClash 与 NAS 协同

- **OpenClash**：订阅、节点、规则与连接管理；提供 Zashboard 与 MetaCubeXD 管理面板入口。
- **NAS Hub（可选）**：将代理核心、DNS 解析或广告过滤卸载到飞牛 NAS；路由器保留 NAT、Wi‑Fi、Mesh 与防火墙。
- NAS 离线、核心异常或延迟过高时自动回退，管理面故障不影响正常上网。
- 支持一次性配对 Token，管理界面仅允许 LAN/VPN 访问，不暴露 WAN。

## AI 智能中枢

- 用自然语言查看网络状态、定位问题和修改设置；改动先生成可预览的动作，确认后执行，并可回滚。
- 本地语义索引覆盖新增页面、路径与操作，不需要记忆配置路径。
- 现有 AI 对话可读取本地空间、设备与网络状态，只做解释和建议，不自动执行高风险动作。

## 界面

<table>
<tr>
<td width="50%"><img src="assets/health.png" alt="健康评估"></td>
<td width="50%"><img src="assets/ai.png" alt="AI 智能中枢"></td>
</tr>
<tr>
<td align="center"><sub>健康评估 · 六个维度</sub></td>
<td align="center"><sub>AI 智能中枢 · 预览后执行</sub></td>
</tr>
<tr>
<td width="50%"><img src="assets/adshield.png" alt="广告拦截"></td>
<td width="50%"><img src="assets/traffic_live.png" alt="流量分析"></td>
</tr>
<tr>
<td align="center"><sub>广告与跟踪拦截 · 按设备策略</sub></td>
<td align="center"><sub>实时流量 · 设备与应用</sub></td>
</tr>
<tr>
<td width="33%"><img src="assets/temp.png" alt="温度"></td>
<td width="33%"><img src="assets/ports.png" alt="以太网接口"></td>
<td width="33%"><img src="assets/caps.png" alt="能力状态"></td>
</tr>
<tr>
<td align="center"><sub>温度 · 七路传感器</sub></td>
<td align="center"><sub>以太网接口 · 端口状态</sub></td>
<td align="center"><sub>能力状态 · 三频并发</sub></td>
</tr>
</table>

---

## 下载

| 版本 | 文件 | 大小 | 适用 |
|:--|:--|:--|:--|
| **v1306h155** | `xr1710g-velix-v1306h155.itb` | 74.4 MiB | XR1710G |

**SHA‑256**

```
3173d0e5c2b3f85775f7f6689af5e8cf8c17545b87d6da871d3b792ebb59c2bc
```

> **v1306h107 及以上版本**可在“固件升级”页面上传 `xr1710g-velix-v1306h155.itb`（选择保留配置），或使用在线更新。
>
> 升级前请备份配置；如需回退，请使用已验证的上一版整包。

<details>
<summary>旧版本升级提示</summary>

- **v1306h90 / v1306h91 / v1306h92**：如网页整包上传停在“处理中”，先在固件升级页使用“增量更新”安装
  [`velix-h91-webupload-fix-20261214.tar.gz`](https://github.com/bitefor/velix/releases/download/v1306h104/velix-h91-webupload-fix-20261214.tar.gz)，
  再升级到 v1306h155。
- **v1306h104 / v1306h106**：如在线更新长时间停在“下载中”，先安装
  [`velix-ota-client-fix-20261215.tar.gz`](https://github.com/bitefor/velix/releases/download/v1306h107/velix-ota-client-fix-20261215.tar.gz)，
  再升级到 v1306h155。

</details>

<div align="center">

<a href="https://github.com/bitefor/velix/releases/tag/v1306h155">
  <img alt="Release notes" src="https://img.shields.io/badge/RELEASE-v1306h155-3ee6c2?style=for-the-badge&labelColor=0b1220">
</a>

<sub>仅提供固件二进制，不包含源代码。升级前请备份配置。</sub>

</div>

---

<div align="center">
<sub>VELIX · 为 XR1710G 打造</sub>
</div>
