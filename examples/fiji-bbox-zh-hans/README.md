# 斐济附近的搜索框，为什么一排序就漏掉了地震？

[Edward Amirain · Vaynerov Technologies](https://vaynerov.com/about#founder)

假设你在做地震目录的地图筛选。读入一个 GeoJSON 边界框后，程序把两个经度从小到大排列，再筛选坐标。地图没有报错，可是斐济附近的两条记录都消失了。用下面两次真实地震和一个虚构的对照点，就能找出原因。

## 先猜哪两个点会留下

[RFC 7946 §5.2](https://www.rfc-editor.org/rfc/rfc7946.html#section-5.2) 给出的斐济示例是 `[177, -20, -178, -16]`，四个数依次为**西界、南界、东界、北界**。沿南纬 18° 从西界向东走，先从东经 177° 走到 180°，再从西经 180° 走到西经 178°，总共走过 **5° 经度**。如果把两个经度排序，就得到 `[-178, -20, 177, -16]`，向东走过的范围变成了 **355°**。

| 样本 | 经度 | 纬度 | 原来的 5° 框 | 排序后的 355° 框 |
|---|---:|---:|---|---|
| [USGS · 2024-07-31（UTC）](https://earthquake.usgs.gov/earthquakes/eventpage/us6000nh4g) | 179.9548 | −17.6696 | 框内 | 框外 |
| [USGS · 2024-11-23（UTC）](https://earthquake.usgs.gov/earthquakes/eventpage/us6000p7aq) | −178.5153 | −17.8504 | 框内 | 框外 |
| 虚构对照点 | 0 | −18 | 框外 | 框内 |

两次地震的震中来自美国地质调查局（USGS）。[打开两点的 GeoJSON 地图或下载数据](fiji-events.geojson)。文件只保留平面定位所需的经度和纬度。最后一行用于测试筛选逻辑。

## 自己核对

把 [check_bbox.py](check_bbox.py) 和 [fiji-events.geojson](fiji-events.geojson) 下载到同一目录（在 GitHub 文件页选择 **Download raw file**），运行 `python3 check_bbox.py`。脚本使用 Python 标准库，可离线运行。

除了表中三点，再看三个容易漏掉的情形：

- 把对照点移到 `[179, -15]`：经度落在窄框内，但它越过了北界，两个框都不应选中它。
- 将同一点分别写成 `[180, -18]` 和 `[-180, -18]`：两种写法代表同一条经线，两次都应落在窄框内。
- 试试西南角和东北角。本练习把边界算在框内，所以两个框都包含这两个角点。

**如果要查 USGS 接口**，同一片区域的参数写法会变。它要求最小经度小于最大经度，并允许最大经度超过 180。西界填 `minlongitude=177`，东界填 `maxlongitude=182`，纬度用 `minlatitude=-20` 和 `maxlatitude=-16`。[打开 2024 年示例查询（震级 ≥ 4.5）](https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2024-01-01&endtime=2025-01-01&minlatitude=-20&maxlatitude=-16&minlongitude=177&maxlongitude=182&minmagnitude=4.5) · [USGS 参数说明](https://earthquake.usgs.gov/fdsnws/event/1/#parameters)

Vaynerov Technologies 在 [Tremor 开发手记](https://vaynerov.com/articles/listening-to-earthquakes)中介绍了如何在三维地球中呈现地震波的传播。这份练习单独检验二维地图的筛选逻辑，使用 USGS 目录提供的震中坐标。本练习在 AI 辅助下编写。
