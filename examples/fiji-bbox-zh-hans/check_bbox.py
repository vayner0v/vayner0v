"""核对斐济附近跨 180° 的二维 GeoJSON 查询框。运行：python3 check_bbox.py"""

import json
from pathlib import Path


def contains(box, point):
    """边界算在框内。坐标顺序为经度、纬度，经度在 [-180, 180] 内。"""
    west, south, east, north = box
    longitude, latitude = point
    span = east - west
    if span < 0:
        span += 360
    eastward_from_west = (longitude - west) % 360
    return south <= latitude <= north and eastward_from_west <= span


def main():
    data_file = Path(__file__).with_name("fiji-events.geojson")
    features = json.loads(data_file.read_text(encoding="utf-8"))["features"]
    fiji = (177, -20, -178, -16)
    other_side = (-178, -20, 177, -16)
    cases = [
        (feature["id"], feature["geometry"]["coordinates"], True, False)
        for feature in features
    ]
    cases.extend([
        ("零度经线", (0, -18), False, True),
        ("北界之外", (179, -15), False, False),
        ("东经 180°", (180, -18), True, False),
        ("西经 180°", (-180, -18), True, False),
        ("西南角", (177, -20), True, True),
        ("东北角", (-178, -16), True, True),
    ])
    print("样本             5° 框    355° 框")
    for label, point, expected_narrow, expected_wide in cases:
        actual = (contains(fiji, point), contains(other_side, point))
        if actual != (expected_narrow, expected_wide):
            raise ValueError(f"{label}: 计算结果 {actual} 与预期不符")
        narrow, wide = ("框内" if value else "框外" for value in actual)
        print(f"{label:<15} {narrow}      {wide}")


if __name__ == "__main__":
    main()
