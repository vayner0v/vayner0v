import CoreGraphics
import ImageIO
import Vision

public enum LabelReading: Equatable {
    case noCode
    case multipleCodes(Int)
    case noText
    case wrongProduct
    case matchesProduct
}

public enum LabelReadError: Error {
    case missingResults
}

public func readLabel(
    image: CGImage,
    orientation: CGImagePropertyOrientation,
    expectedPayload: String
) throws -> LabelReading {
    let request = VNDetectBarcodesRequest()
    request.symbologies = [.qr]
    let handler = VNImageRequestHandler(cgImage: image, orientation: orientation)
    try handler.perform([request])

    guard let observations = request.results else { throw LabelReadError.missingResults }
    guard !observations.isEmpty else { return .noCode }
    guard observations.count == 1 else { return .multipleCodes(observations.count) }
    guard let text = observations[0].payloadStringValue else { return .noText }
    return text.utf8.elementsEqual(expectedPayload.utf8) ? .matchesProduct : .wrongProduct
}
