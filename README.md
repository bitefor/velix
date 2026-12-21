<p align="center">
  <img src="assets/readme/hero-header.png" width="100%" alt="VELIX — 全屋网络，一眼看清。">
</p>

<p align="center">
  <a href="https://github.com/bitefor/velix/releases/latest/download/xr1710g-velix-v1306h164.itb">
    <img src="assets/readme/btn-download.svg?v=v1306h164-55aab202" height="42" alt="下载 v1306h164">
  </a>
  &nbsp;&nbsp;
  <a href="https://github.com/bitefor/velix/releases/tag/v1306h164">
    <img src="assets/readme/btn-release.svg" height="42" alt="版本说明">
  </a>
</p>

<p align="center">
  <sub>
    <a href="#overview">总览</a> &nbsp;·&nbsp;
    <a href="#wifi">Wi‑Fi</a> &nbsp;·&nbsp;
    <a href="#connectivity">连接</a> &nbsp;·&nbsp;
    <a href="#security">安全</a> &nbsp;·&nbsp;
    <a href="#ai">AI</a> &nbsp;·&nbsp;
    <a href="#download">下载</a>
  </sub>
</p>

<p align="center">
  <a href="assets/readme/hero.png">
    <img src="assets/readme/hero.png" width="100%" alt="VELIX 仪表板：互联网状态、健康评估、CPU 与以太网接口">
  </a>
</p>

<a name="overview"></a>
## 全屋状态，一眼看清。

仪表板集中呈现互联网状态、以太网接口、Wi‑Fi、CPU、温度与健康评估。常用信息不必翻找，异常变化会自然浮现。

<p align="center">
  <a href="assets/readme/overview.png">
    <img src="assets/readme/overview.png" width="100%" alt="VELIX 网络拓扑与设备详情">
  </a>
</p>

本地设备识别库收录 3,558 条型号与 6,214 条别名，覆盖 351 个品牌。结合 DHCP、mDNS 与 UPnP 信息，每台终端都能看到品牌、系列或精确型号，以及识别依据与置信度。

<a name="wifi"></a>
## Wi‑Fi 7，覆盖到每个房间。

2.4G、5G 与 6G 三频 Wi‑Fi 7，支持 160 / 320 MHz、MLO 与 Smart Connect。

<p align="center">
  <a href="assets/readme/spatial.png">
    <img src="assets/readme/spatial.png" width="100%" alt="Wi‑Fi 覆盖热力图、空间活动图与 T1 信道体检">
  </a>
</p>

导入户型图，拿着手机走一圈，就能生成全屋覆盖热力图。空间活动图、Mesh 漫游、信道体检与低风险联动共用同一套本地数据；三步开始识别，默认界面只保留必要步骤。

T1 原始频谱只在手动点击时短时采集，FFT 与瀑布图在浏览器本地计算。所有空间分析均为只读，不保存原始 CSI/IQ 或人员身份，也不会自动修改 Wi‑Fi、射频或回程。

<a name="connectivity"></a>
## 两条线路，一份稳定。

WAN2 可使用 10G 或 1G LAN 口，支持自动获取、静态 IP 与 PPPoE。故障转移与负载均衡按需选择；负载均衡按连接分配，单条连接仍使用单个 WAN，页面会显示当前生效状态与权重比例。关闭双线路后，端口和防火墙设置会自动恢复，WAN1 保持在线。

<p align="center">
  <a href="assets/readme/connectivity.png">
    <img src="assets/readme/connectivity.png" width="100%" alt="双线路配置与 IPv6 前缀委派">
  </a>
</p>

IPv6 自动承接上游 `/62`、`/60`、`/56` 前缀委派，支持 LAN 前缀计算、relay/PD 自愈与 RA 检查。WAN1 物理端口同样可配置；应用后需在 180 秒内确认保留，否则自动回滚。

<a name="security"></a>
## 安全与代理，各司其职。

DNS 级广告拦截、双向 IPS、IPv6 防火墙与本机 OpenClash 协同工作。OpenClash 提供订阅、节点、规则与连接管理，以及 Zashboard 和 MetaCubeXD 入口。

<p align="center">
  <a href="assets/readme/security.png">
    <img src="assets/readme/security.png" width="100%" alt="KaelWard 广告拦截洞察与 NAS Hub 协同架构">
  </a>
</p>

需要更多余量时，可将代理核心、DNS 或广告过滤交给飞牛 NAS。路由器保留 NAT、Wi‑Fi、Mesh 与防火墙；NAS 离线或异常时自动回退，不影响正常上网。配对使用一次性 Token，管理界面仅允许 LAN/VPN 访问。

<a name="ai"></a>
## 说一句话，完成设置。

AI 读取本地网络状态，把自然语言转换成可预览的操作。确认后执行，随时可以回滚。

<p align="center">
  <a href="assets/readme/ai.png">
    <img src="assets/readme/ai.png" width="100%" alt="VELIX AI 操作台">
  </a>
</p>

本地语义索引覆盖新增页面、路径与操作，不需要记住设置在哪。它也能辅助判断设备品牌与型号；云端 AI 不可用时，保留本地规则结果。修改设置前会先给出操作单，由你确认。

<p align="center">
  <sub>页面按需加载，状态通过统一快照与 WebSocket 更新。离屏卡片降低刷新频率，维护任务错峰运行。<br>前台更快，后台更轻。</sub>
</p>

---

<a name="download"></a>
## 准备好升级了吗？

<p align="center">
  <sub>v1306h164 &nbsp;·&nbsp; XR1710G 整包 &nbsp;·&nbsp; 60.7 MiB</sub>
</p>

<p align="center">
  <a href="https://github.com/bitefor/velix/releases/latest/download/xr1710g-velix-v1306h164.itb">
    <img src="assets/readme/btn-download.svg?v=v1306h164-55aab202" height="42" alt="下载 v1306h164">
  </a>
  &nbsp;&nbsp;
  <a href="https://github.com/bitefor/velix/releases/tag/v1306h164">
    <img src="assets/readme/btn-release.svg" height="42" alt="版本说明">
  </a>
</p>

<details>
<summary><strong>校验信息与升级说明</strong></summary>

<br>

**文件** `xr1710g-velix-v1306h164.itb`

**SHA‑256**

```text
91c4e7f26229d12c83e7248b628692c17928b8f61ff100641b98a44b78576c63
```

**升级方式**

- **v1306h107 及以上**：在“固件升级”页面上传 `xr1710g-velix-v1306h160.itb`（选择保留配置），或使用在线更新。
- **v1306h90 / v1306h91 / v1306h92**：如果整包上传停在“处理中”，先用增量更新安装 [`velix-h91-webupload-fix-20261214.tar.gz`](https://github.com/bitefor/velix/releases/download/v1306h104/velix-h91-webupload-fix-20261214.tar.gz)，再升级到 v1306h164。
- **v1306h104 / v1306h106**：如果在线更新停在“下载中”，先安装 [`velix-ota-client-fix-20261215.tar.gz`](https://github.com/bitefor/velix/releases/download/v1306h107/velix-ota-client-fix-20261215.tar.gz)，再升级到 v1306h164。
- 升级前请备份配置；如需回退，请使用已验证的上一版整包。

</details>

<br>

<p align="center">
  <sub>仅提供固件二进制，不包含源代码。</sub>
</p>

<p align="center">
  <sub>VELIX &nbsp;·&nbsp; 为 XR1710G 打造</sub>
</p>
