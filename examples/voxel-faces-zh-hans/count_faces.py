"""Count unit-square faces adjacent to air in the accompanying voxel exercise."""

DIRECTIONS = (
    (1, 0, 0), (-1, 0, 0),
    (0, 1, 0), (0, -1, 0),
    (0, 0, 1), (0, 0, -1),
)


def exposed_faces(blocks_to_count, occupied_world):
    faces = 0
    for x, y, z in blocks_to_count:
        for dx, dy, dz in DIRECTIONS:
            if (x + dx, y + dy, z + dz) not in occupied_world:
                faces += 1
    return faces


def main():
    slab = {(x, 0, z) for x in range(3) for z in range(3)}
    ring = slab - {(1, 0, 1)}
    print("中间空着：", exposed_faces(ring, ring))
    print("中间填满：", exposed_faces(slab, slab))

    left = {(15, 0, 0)}
    right = {(16, 0, 0)}
    world = left | right
    print("只查本区块：", exposed_faces(left, left) + exposed_faces(right, right))
    print("按世界坐标查：", exposed_faces(left, world) + exposed_faces(right, world))
    print("删去右块后，左块露出的面数：", exposed_faces(left, left))


if __name__ == "__main__":
    main()
