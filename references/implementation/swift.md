# Swift & Core Animation

[Common Motion Animations](../../SKILL.md)

Implement a layer entrance, path or composition on an Apple platform.

**Check the result** · Set final model values and inspect the layer after the animation expires. Compare the exported frame duration with the intended rational timebase.

- [7.4 Swift: CALayer Entrance](#74-swift-calayer-entrance)
- [7.5 Swift: Rational Frame Timing](#75-swift-rational-frame-timing)
- [11.9 Swift: Path Animation](#119-swift-path-animation)
- [11.10 Swift: AVFoundation Composition Timing](#1110-swift-avfoundation-composition-timing)

## 7.4 Swift: CALayer Entrance

This Apple-platform example animates position and opacity. Set model-layer values as well as presentation animations so the final state persists.

~~~swift
import QuartzCore

func animateTitleLayer(_ layer: CALayer, to position: CGPoint) {
    let duration: CFTimeInterval = 0.65
    let move = CABasicAnimation(keyPath: "position")
    move.fromValue = CGPoint(x: position.x, y: position.y + 48)
    move.toValue = position
    move.duration = duration
    move.timingFunction = CAMediaTimingFunction(
        controlPoints: 0.22, 1.0, 0.36, 1.0
    )

    let fade = CABasicAnimation(keyPath: "opacity")
    fade.fromValue = 0.0
    fade.toValue = 1.0
    fade.duration = duration * 0.8
    fade.timingFunction = CAMediaTimingFunction(name: .easeOut)

    CATransaction.begin()
    CATransaction.setDisableActions(true)
    layer.position = position
    layer.opacity = 1.0
    CATransaction.commit()
    let group = CAAnimationGroup()
    group.animations = [move, fade]
    group.duration = duration
    layer.add(group, forKey: "title.reveal")
}
~~~

The caller owns the layer, coordinate space, and lifecycle. Choose the call site according to whether the layer is hosted by UIKit, AppKit, or a custom render pipeline.

## 7.5 Swift: Rational Frame Timing

Use integer frame indices and preserve the project frame rate as a numerator/denominator pair. This avoids treating 30000/1001 as exactly 29.97.

~~~swift
struct FrameRange {
    let start: Int64
    let endExclusive: Int64
    var frameCount: Int64 { max(0, endExclusive - start) }
}

func frameIndex(
    seconds: Double,
    fpsNumerator: Int64,
    fpsDenominator: Int64
) -> Int64 {
    precondition(seconds >= 0 && fpsNumerator > 0 && fpsDenominator > 0)
    precondition(seconds.isFinite)
    let exact = seconds * Double(fpsNumerator) / Double(fpsDenominator)
    precondition(exact < Double(Int64.max))
    return Int64(exact.rounded(.toNearestOrAwayFromZero))
}

let titleRange = FrameRange(
    start: frameIndex(seconds: 0.20, fpsNumerator: 30, fpsDenominator: 1),
    endExclusive: frameIndex(seconds: 0.85, fpsNumerator: 30, fpsDenominator: 1)
)
~~~
For nonnegative timestamps this example rounds half frames upward. Round absolute boundaries once, then subtract indices. At 30 fps, 0.20 s maps to frame 6 and 0.85 s maps to boundary 26, giving 20 samples. Prefer rational media time for frame-critical edits.

## 11.9 Swift: Path Animation

~~~swift
import QuartzCore
import CoreGraphics

func addPathMotion(to layer: CALayer, path: CGPath, duration: CFTimeInterval) {
    precondition(duration.isFinite && duration > 0 && !path.isEmpty)
    let motion = CAKeyframeAnimation(keyPath: "position")
    motion.path = path
    motion.duration = duration
    motion.calculationMode = .linear
    // Preserve the existing orientation after playback. For tangent tracking,
    // also persist the final tangent angle on a dedicated child layer.
    motion.timingFunction = CAMediaTimingFunction(name: .easeInEaseOut)

    CATransaction.begin()
    CATransaction.setDisableActions(true)
    layer.position = path.currentPoint
    CATransaction.commit()
    layer.add(motion, forKey: "motion.path")
}
~~~

For persistent final state, set the model-layer position to the path endpoint before adding the explicit animation. The linear calculation mode allows the overall timing function to shape temporal progress. If constant spatial speed is more important, switch to paced mode and remove the timing function because paced mode ignores timing functions and key times. For frame-based export, evaluate at presentation time rather than depending on interactive playback state.

## 11.10 Swift: AVFoundation Composition Timing

~~~swift
import AVFoundation
import CoreGraphics
import CoreMedia

func makeVideoComposition(
    renderSize: CGSize,
    frameDuration: CMTime,
    instruction: any AVVideoCompositionInstructionProtocol
) -> AVMutableVideoComposition {
    let composition = AVMutableVideoComposition()
    composition.renderSize = renderSize
    composition.frameDuration = frameDuration
    composition.instructions = [instruction]
    return composition
}

// Example only: use the project's actual frame rate.
let frameDuration = CMTime(value: 1, timescale: 30)
~~~

This is a composition setup fragment, not a complete export pipeline. Production export also configures source tracks, instructions, audio, preset, output type, destination, and completion/error handling.

---

**Related modules** · [Frame Timing & Periodic Sampling](timebase.md) · [Coordinates & Renderer Adaptation](coordinates.md)
