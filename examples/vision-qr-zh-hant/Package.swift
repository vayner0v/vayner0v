// swift-tools-version: 5.9
import PackageDescription

let package = Package(
    name: "ProductLabelExample",
    platforms: [.iOS(.v16), .macOS(.v13)],
    products: [.library(name: "LabelReader", targets: ["LabelReader"])],
    targets: [
        .target(name: "LabelReader"),
        .testTarget(
            name: "LabelReaderTests",
            dependencies: ["LabelReader"],
            resources: [.process("Fixtures")]
        )
    ]
)
