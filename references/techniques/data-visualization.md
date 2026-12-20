# 4.10 Data Visualization Animation

[Common Motion Animations](../../SKILL.md) · [Visual studies](../../examples/data.md)

Animate quantities, trend lines, comparisons or source-driven labels.

**Check the result** · Recompute the finished marks from the input values. Match units and baseline, then check that an intermediate frame cannot be read as a final value.

- [4.10.1 Animated Charts](#4101-animated-charts)
- [4.10.2 Bar Chart Animation](#4102-bar-chart-animation)
- [4.10.3 Line Chart Animation](#4103-line-chart-animation)
- [4.10.4 Pie & Donut Chart Animation](#4104-pie--donut-chart-animation)
- [4.10.5 Number Counter Animation](#4105-number-counter-animation)
- [4.10.6 Infographic Animation](#4106-infographic-animation)
- [4.10.7 Data-Driven Motion](#4107-data-driven-motion)
- [4.10.8 Quantitative Integrity and Annotation](#4108-quantitative-integrity-and-annotation)

<details>
<summary>Original references · Data Visualization Animation</summary>

![Original Data Visualization Animation · DVA1.gif](../../assets/movement-techniques/DVA1.gif)

</details>

Transforms statistical datasets and abstract metrics into clear, precise, and immediately understandable visual narratives.

## 4.10.1 Animated Charts

Temporally structures statistical charts so that axes, legends, and data series appear according to a visual hierarchy, guiding the viewer's attention from the underlying structure to the results.

**Study check** · Stage the axes before revealing bars from left to right. Compare heights only after all bars have settled.

[Motion preview](../../assets/studies/431-animated-charts-1.gif) · [Annotated frames](../../assets/studies/431-animated-charts-1.png) · [Five studies](../../examples/data.md#animated-charts)

## 4.10.2 Bar Chart Animation

Progressively grows vertical or horizontal bars from the zero baseline to their final values, using smooth deceleration curves (*Ease Out*) to emphasize magnitude comparisons.

**Study check** · Grow all five bars from the same zero baseline. Each unit occupies 14 scene pixels on the fixed scale.

[Motion preview](../../assets/studies/436-bar-chart-animation-1.gif) · [Annotated frames](../../assets/studies/436-bar-chart-animation-1.png) · [Five studies](../../examples/data.md#bar-chart-animation)

## 4.10.3 Line Chart Animation

Continuously draws trend lines along the time axis using techniques such as Trim Paths, frequently accompanied by highlighted data points and filled areas that reveal historical variations and peaks.

**Study check** · Connect samples in category order. Reveal along the horizontal axis so each interval receives equal time.

[Motion preview](../../assets/studies/441-line-chart-animation-1.gif) · [Annotated frames](../../assets/studies/441-line-chart-animation-1.png) · [Five studies](../../examples/data.md#line-chart-animation)

## 4.10.4 Pie & Donut Chart Animation

Sequentially or simultaneously fills angular sectors in proportion to their represented percentages, using emphasis animations such as radial offsets to isolate specific segments.

**Study check** · Scale all sweep angles together. The center shows the final total and the legend lists component values.

[Motion preview](../../assets/studies/446-pie-donut-chart-animation-1.gif) · [Annotated frames](../../assets/studies/446-pie-donut-chart-animation-1.png) · [Five studies](../../examples/data.md#pie--donut-chart-animation)

## 4.10.5 Number Counter Animation

Dynamically increments numerical values through mathematical expressions or slider controls, synchronized with the visual growth of charts to reinforce quantitative precision.

**Study check** · Compute the displayed integer and the indicator from the same progress. Round only at the formatting step.

[Motion preview](../../assets/studies/451-number-counter-animation-1.gif) · [Annotated frames](../../assets/studies/451-number-counter-animation-1.png) · [Five studies](../../examples/data.md#number-counter-animation)

## 4.10.6 Infographic Animation

Integrates vector icons, flowcharts, maps, and kinetic typography to explain complex processes, causal relationships, or organizational systems in an educational and accessible manner.

**Study check** · Highlight the nodes in dependency order and keep earlier stages visible as the next stage activates.

[Motion preview](../../assets/studies/456-infographic-animation-1.gif) · [Annotated frames](../../assets/studies/456-infographic-animation-1.png) · [Five studies](../../examples/data.md#infographic-animation)

## 4.10.7 Data-Driven Motion

Automates animation by allowing external data files, such as CSV spreadsheets or JSON structures, to directly control keyframes, text, and graphic element dimensions without manual intervention.

**Study check** · Read the top row as source values. Drive each bar from the corresponding entry using the same fixed scale.

[Motion preview](../../assets/studies/461-data-driven-motion-1.gif) · [Annotated frames](../../assets/studies/461-data-driven-motion-1.png) · [Five studies](../../examples/data.md#data-driven-motion)

## 4.10.8 Quantitative Integrity and Annotation

The animation must preserve the meaning of the data. Keep units, baselines, scale type, category order, and source values explicit. Do not truncate an axis, change a scale, or normalize values in a way that exaggerates a difference without clearly labeling the transformation. When a chart animates from zero or from a prior value, make the starting state clear so the viewer does not mistake an intermediate frame for the final result.

Keep labels attached to the data they explain. Avoid moving axes, legends, or categories in a way that changes apparent comparisons mid-animation unless the transformation itself is explained. Use consistent color mapping across scenes. Distinguish missing, zero, and unavailable values. Include date range, source, uncertainty, and sample size when relevant to interpretation. Provide a final hold long enough to read key values and caveats.

**Study check** · Hold bar geometry fixed and move only the annotation. Compare each highlighted number against the zero baseline.

[Motion preview](../../assets/studies/466-quantitative-integrity-and-annotation-1.gif) · [Annotated frames](../../assets/studies/466-quantitative-integrity-and-annotation-1.png) · [Five studies](../../examples/data.md#quantitative-integrity-and-annotation)

---

**Related modules** · [Composition & Visual Hierarchy](../shared-principles/composition.md) · [Timing & Spacing](../shared-principles/timing-spacing.md)
