import ImageIO
import LabelReader
import XCTest

final class LabelReaderTests: XCTestCase {
    private let productA17 = "https://example.org/p/A17"

    private func readFixture(_ name: String, expecting url: String) throws -> LabelReading {
        let file = try XCTUnwrap(Bundle.module.url(forResource: name, withExtension: "png"))
        let source = try XCTUnwrap(CGImageSourceCreateWithURL(file as CFURL, nil))
        let image = try XCTUnwrap(CGImageSourceCreateImageAtIndex(source, 0, nil))
        return try readLabel(image: image, orientation: .up, expectedPayload: url)
    }

    func testSingleLabelMatchesProduct() throws {
        XCTAssertEqual(try readFixture("product-id", expecting: productA17), .matchesProduct)
    }

    func testReadableCodeForDifferentProduct() throws {
        XCTAssertEqual(try readFixture("product-id", expecting: "https://example.org/p/A18"), .wrongProduct)
    }

    func testBlankImage() throws {
        XCTAssertEqual(try readFixture("blank", expecting: productA17), .noCode)
    }

    func testTwoLabelsRequireSelection() throws {
        XCTAssertEqual(try readFixture("two-labels", expecting: productA17), .multipleCodes(2))
    }
}
