# all-pattern

# Pattern Discovery: Sale Price

**Feature:** SalePrice  
**Identified Pattern:** U

![Screenshot](imag/Figure_7.png)
![Screenshot](imag/Figure_8.png)
## Observation

The original-order scatter plot shows a repeated U-shaped structure across the data points. Several high peaks appear between broader lower-value sections.

The yellow line is manually drawn to highlight the repeated pattern, showing the sequence of peaks and valleys across the dataset.

## Data Density

An important observation is that the U-shaped lower sections contain more data points than the upper peak regions.

- **Lower sections:** Higher concentration of data points.
- **Upper sections:** Fewer data points, with some widely spread high-value observations.
- **Outliers:** A small number of observations extend far above the main distribution.

## Original Order vs. Shuffled Order

- **Original order:** The repeated U-shaped arrangement is clearly visible.
- **Shuffled order:** The sequential pattern becomes disorganized.
- **Overall distribution:** The general spread and range of SalePrice values remain visually similar.

## Conclusion

SalePrice is classified as a **U pattern**. The original ordering reveals repeated U-shaped sections, with greater data density in the lower-value regions than around the peaks.

This is a visual observation. Further analysis is needed to determine why the pattern appears and whether it is statistically significant.

# Pattern Discovery: Covered Land Area (SF)

![Screenshot](imag/Figure_1.png)
![Screenshot](imag/Figure_2.png)

## 1. Feature
- Variable: Covered Land Area (SF)
- Identified pattern: Wave

## 2. Pattern Observation

While examining the scatter plot in its original dataset order, I discovered a repeated wave-like structure along the lower boundary of the data points.

The structure repeats again and again throughout the observation sequence.

Each repetition contains:
- A rise.
- A peak.
- A fall.
- A valley.
- Another rise, beginning the next cycle.

I manually traced this repeating structure using a yellow line to make the observed pattern visible.

## 3. Original Order vs. Shuffled Order

**Original Order**
- Repeated wave-like structures are visible.
- Peaks and valleys appear successively.
- The pattern continues across the dataset.

**Shuffled Order**
- The observations lose their original sequential arrangement.
- The repeated wave-like structure is no longer visually organized.

## 4. Initial Finding

The original-order visualization reveals a repeating wave-like structure along the lower boundary of Covered Land Area (SF).

The shuffled visualization disrupts this visible repetition.

This suggests that the observed wave pattern may be associated with the original ordering of the dataset.

## 5. Research Hypothesis

The lower boundary of Covered Land Area (SF) contains a potentially repeating, order-dependent wave structure.

Further investigation is required to determine why the repetition occurs and whether it can be reproduced in other datasets.

## 6. Classification
- Feature: Covered Land Area (SF)
- Pattern: Wave
- Key characteristic: Repeated peaks and valleys.
- Identification: Visual observation and manual tracing.
- Status: Preliminary discovery; statistical validation pending.


# Pattern Discovery: Total Indoor Area (SF)

![Screenshot](imag/Figure_3.png)
![Screenshot](imag/Figure_4.png)

## 1. Feature Information
- Dataset: House Dataset
- Feature: Total Indoor Area (SF)
- Identified pattern: Wave

## 2. Pattern Observation

While examining the scatter plot in its original dataset order, I identified a repeating wave-like structure in the distribution of data points.

The pattern is not limited to the lower boundary. The overall arrangement of blue data points also displays repeated structures across the observation sequence.

The yellow line is manually drawn to highlight the lower boundary and make the repeating structure easier to observe.

### Key characteristics

- The structure repeats again and again across the dataset.
- Multiple peaks and valleys appear in sequence.
- Data points occupy the central regions of the U-shaped sections.
- The pattern is visible in the overall distribution, not just in the yellow boundary.
- Individual sections may resemble U-shaped curves, but the overall repeating structure is classified as Wave.

## 3. Original Order vs. Shuffled Order

**Original Order**
- Repeated structures are visible throughout the scatter plot.
- The data points display an organized sequence.
- The wave-like structure repeats across multiple sections.

**Shuffled Order**
- The original observation sequence is rearranged.
- The previously visible repeating organization is disrupted.
- The same overall values remain, but their positions change.

## 4. Research Finding

The Total Indoor Area (SF) visualization displays a repeating wave-like structure in its original observation order.

The structure involves the overall distribution of data points, including the central regions of the repeated sections.

The shuffled visualization no longer displays the same organized sequence.

This suggests that the observed structure may be associated with the original ordering of the dataset.

## 5. Pattern Classification

| Property | Observation |
|---|---|
| Feature | Total Indoor Area (SF) |
| Pattern | Wave |
| Repetition | Repeated across the dataset |
| Shape characteristics | Peaks, valleys and U-shaped sections |
| Data distribution | Points occupy the central regions |
| Identification method | Visual observation and manual tracing |
| Validation | Preliminary; further testing required |

## 6. Conclusion

Total Indoor Area (SF) exhibits a repeated wave-like structure in the original-order visualization.

The important discovery is the repetition of the overall data structure, rather than simply the U-shaped appearance of individual sections.


# Pattern Discovery: Total Living Area

**Feature:** Total Living Area  
**Identified Pattern:** Weak Wave

![Screenshot](imag/Figure_5.png)
![Screenshot](imag/Figure_6.png)

## Observation

The original-order scatter plot shows a weak repeating wave-like structure across the data points. The lower boundary has several rises and drops, but the repeated sections are less clearly defined than in the Total Indoor Area feature.

The yellow line is manually drawn to highlight the possible repeating structure along the lower boundary. The pattern is not perfectly consistent, and some sections are more pronounced than others.

## Original Order vs. Shuffled Order

- **Original order:** Some repeated wave-like variations are visible along the lower boundary.
- **Shuffled order:** The sequential structure becomes less organized.
- **Overall distribution:** The general spread of values remains visually similar.

## Conclusion

Total Living Area is classified as a **Weak Wave**. A repeating structure is visually observable in the original order, but it is less distinct and consistent than a strong wave pattern.

This is a visual observation that requires further statistical testing.


# Pattern Discovery: Garage Area

**Feature:** Garage Area  
**Identified Pattern:** V

![Screenshot](imag/Figure_9.png)
![Screenshot](imag/Figure_10.png)


## Observation

The original-order scatter plot shows a repeated V-shaped structure along the lower boundary of the data distribution.

The yellow line is manually drawn to highlight the repeated pattern. The valleys vary in shape: some are broad and rounded, while others are sharper and narrower.

## Additional Observation: Zero Values

A noticeable number of observations have a Garage Area value of zero.

- Zero values appear in groups in the original order.
- These groups are visible along the bottom of the scatter plot.
- After shuffling, the zero values are spread across the horizontal axis.

This grouping is a separate observation from the V-shaped pattern.

## Original Order vs. Shuffled Order

- **Original order:** Repeated V-shaped structures and grouped zero values are visible.
- **Shuffled order:** The sequential arrangement becomes less organized.
- **Overall distribution:** The general spread of Garage Area values remains visually similar.

## Conclusion

Garage Area is classified as a **V pattern**. The original ordering reveals repeated V-shaped sections along the lower boundary, as well as groups of zero values.

These are visual observations that require further statistical investigation to determine their causes.


# Pattern Discovery: Gr Liv Area

**Feature:** Gr Liv Area (Ground Living Area)  
**Identified Pattern:** C  
**Shape Description:** Repeated C-shaped curves

![Screenshot](imag/Figure_11.png)
![Screenshot](imag/Figure_12.png)

## Observation

The original-order scatter plot shows repeated curved structures along the lower boundary of the data distribution.

These formations resemble C-shaped curves. Their sizes and shapes vary across the dataset, but the curved structure appears repeatedly.

The yellow line is manually drawn to highlight these formations.

## Data Distribution

- Most observations are concentrated in the central value range.
- Fewer observations appear at the extreme high and low values.
- Several high-value outliers extend above the main distribution.

## Original Order vs. Shuffled Order

- **Original order:** Repeated C-shaped formations are visually noticeable.
- **Shuffled order:** The sequential arrangement becomes less organized.
- **Overall distribution:** The general spread of values remains visually similar.

## Conclusion

Gr Liv Area is classified as a **C pattern**, described as repeated C-shaped curves along the lower boundary of the original-order distribution.

This classification describes the visible geometry. Further statistical testing is needed to investigate the pattern and its possible causes.


# Pattern Discovery: 2nd Flr SF

**Feature:** 2nd Flr SF (Second Floor Square Feet)  
**Suggested Pattern:** Irregular Wave  
**Shape Description:** Repeated irregular peaks and valleys

![Screenshot](imag/Figure_13.png)
![Screenshot](imag/Figure_14.png)


## Observation

The original-order scatter plot shows a repeating but irregular structure along the lower boundary of the data distribution.

The yellow line is manually drawn to highlight the pattern. It shows several valleys and peaks, but their sizes, depths, and spacing are not consistent.

Some valleys are rounded, while others are narrow and sharp.

## Additional Observation: Zero Values

A very large number of observations have a value of exactly zero.

- Zero values form a continuous band along the bottom of the plot.
- This band remains visible in both original and shuffled orders.
- The zero-value observations should be investigated separately from the repeating shape.

## Original Order vs. Shuffled Order

- **Original order:** The irregular sequence of peaks and valleys is visible along the lower boundary.
- **Shuffled order:** The sequential arrangement becomes less organized.
- **Overall distribution:** The general spread of values and the zero-value band remain visually similar.

## Conclusion

2nd Flr SF is provisionally classified as an **Irregular Wave**. The original ordering reveals repeated but inconsistent peaks and valleys along the lower boundary.

The large number of zero values is an additional important observation. Further statistical investigation is needed to understand these structures and their possible causes.


# Pattern Discovery: Year Remod/Add

**Feature:** Year Remod/Add  
**Suggested Pattern:** Repeated Baseline-and-Spike  
**Shape Description:** Repeated tall, narrow spikes rising from a common baseline

![Screenshot](imag/Figure_15.png)
![Screenshot](imag/Figure_16.png)


## Observation

The original-order scatter plot shows a distinctive repeated structure.

Many observations are concentrated at the baseline value of **1950**. At several intervals, the points rise sharply into tall, narrow formations and then return to the baseline.

The yellow line is manually drawn to highlight this repeated baseline-and-spike structure. The spikes vary in height and width; they are not identical.

## Additional Observations

- **Baseline:** The value 1950 appears very frequently.
- **Upper concentration:** Many observations are concentrated around 2000–2010.
- **Spike variation:** Some spikes reach much higher values than others.
- **Data distribution:** The values are not evenly distributed across the year range.

The frequent value of 1950 should be investigated. It may represent a default or placeholder value rather than an actual remodeling year.

## Original Order vs. Shuffled Order

- **Original order:** The repeated baseline-and-spike arrangement is clearly visible.
- **Shuffled order:** The sequential arrangement disappears.
- **Overall distribution:** The concentration around 1950 and 2000–2010 remains visually similar.

## Conclusion

Year Remod/Add is provisionally described as a **Repeated Baseline-and-Spike Pattern**. Its main visual characteristic is the repeated rise from the 1950 baseline into narrow spikes.

This structure is different from an ordinary Wave, U, or V pattern. Further investigation is needed to determine why these repeated formations occur and what the 1950 values represent.



# Pattern Discovery: Garage Yr Blt

**Feature:** Garage Yr Blt (Garage Year Built)  
**Identified Pattern:** Perfect V  
**Shape Description:** Repeated V-shaped formations

![Screenshot](imag/Figure_17.png)
![Screenshot](imag/Figure_18.png)
![Screenshot](imag/Figure_19.png)


## Observation

The original unzoomed scatter plot initially makes the structure difficult to identify because most nonzero values are compressed into a narrow vertical range.

After zooming in, a repeated structure becomes clearly visible along the lower boundary of the original-order distribution.

The yellow line is manually drawn to highlight the repeated V-shaped valleys. The formations appear at several intervals across the original row sequence.

## Additional Observation: Zero Values

- A number of observations have a value of exactly zero.
- These values form a separate band along the bottom of the unzoomed plot.
- They should be investigated separately from the nonzero Garage Yr Blt values.

## Original Order vs. Shuffled Order

- **Original order:** The zoomed view reveals repeated V-shaped formations.
- **Shuffled order:** The sequential arrangement disappears, and the values become more randomly distributed across the horizontal axis.
- **Overall distribution:** The underlying value range remains visually similar.

## Importance of Zooming

The unzoomed visualization hides much of the structure because of the scale. Zooming in makes the repeated formations easier to observe.

This demonstrates that visualization scale can strongly affect pattern detection.

## Conclusion

Garage Yr Blt is classified as a **Perfect V** pattern based on the repeated V-shaped formations visible in the zoomed original-order scatter plot.

This is a visual classification. Further statistical testing is required to verify the consistency and significance of the pattern.

# Categorical Feature Combinations

**Dataset:** Ames Housing  
**Total Observations:** 2,930  
**Features Examined:** 4  
**Analysis Type:** Categorical Combination Frequency Analysis

## 1. Feature Information

This analysis examines four categorical features:

| Feature | Categories | Total Categories |
|---|---|---:|
| MS Zoning | RL, RH, FV, RM, C (all), I (all), A (agr) | 7 |
| Street | Pave, Grvl | 2 |
| Lot Shape | IR1, Reg, IR2, IR3 | 4 |
| Land Contour | Lvl, HLS, Bnk, Low | 4 |

**Total Possible Combinations**

\[
7 \times 2 \times 4 \times 4 = 224
\]

## 2. Analysis Method

I examined every possible combination of the four categorical features.

For each combination, I filtered the dataset using all four conditions simultaneously and counted the matching records.

Each combination represents a unique arrangement of the four categorical values.

- `Count Total` represents the number of houses matching the complete combination.
- A count of zero means no matching records exist in the dataset.
- All 224 combinations are retained, including zero-count combinations.
- The combinations are sorted in descending order by frequency.

The original filtering output has the shape `(Count, 95)`, where 95 represents the number of columns in the filtered DataFrame.

## 3. Categorical Combination Frequency Table

The complete table is sorted from the highest frequency to the lowest frequency.

`Position` identifies the exact order of each combination, making it possible to identify the top 10 and other frequently occurring combinations.

| Position | MS Zoning | Street | Lot Shape | Land Contour | Count Total |
|---:|:---:|:---:|:---:|:---:|---:|
| 1 | RL | Pave | Reg | Lvl | 1,198 |
| 2 | RL | Pave | IR1 | Lvl | 775 |
| 3 | RM | Pave | Reg | Lvl | 398 |
| 4 | FV | Pave | Reg | Lvl | 96 |
| 5 | RL | Pave | IR1 | HLS | 68 |
| 6 | RL | Pave | Reg | Bnk | 53 |
| 7 | RL | Pave | IR2 | Lvl | 53 |
| 8 | FV | Pave | IR1 | Lvl | 39 |
| 9 | RL | Pave | IR1 | Bnk | 26 |
| 10 | RL | Pave | IR1 | Low | 26 |
| 11 | RL | Pave | Reg | HLS | 25 |
| 12 | RL | Pave | Reg | Low | 19 |
| 13 | RM | Pave | Reg | Bnk | 16 |
| 14 | C (all) | Pave | Reg | Lvl | 16 |
| 15 | RH | Pave | Reg | Lvl | 14 |
| 16 | RM | Pave | IR1 | Lvl | 14 |
| 17 | RM | Pave | IR1 | HLS | 13 |
| 18 | RL | Pave | IR3 | Lvl | 9 |
| 19 | RM | Pave | IR1 | Bnk | 8 |
| 20 | RL | Pave | IR2 | Low | 7 |
| 21 | RL | Pave | IR2 | HLS | 5 |
| 22 | RH | Pave | IR1 | Lvl | 4 |
| 23 | RH | Pave | Reg | Bnk | 4 |
| 24 | FV | Pave | IR2 | Lvl | 4 |
| 25 | RM | Pave | Reg | HLS | 4 |
| 26 | RL | Grvl | Reg | Lvl | 3 |
| 27 | C (all) | Grvl | Reg | Bnk | 3 |
| 28 | RL | Pave | IR3 | Low | 2 |
| 29 | RH | Pave | IR2 | Lvl | 2 |
| 30 | RM | Pave | Reg | Low | 2 |
| 31 | RM | Pave | IR3 | Bnk | 2 |
| 32 | C (all) | Pave | IR1 | Lvl | 2 |
| 33 | RL | Pave | IR2 | Bnk | 1 |
| 34 | RL | Pave | IR3 | HLS | 1 |
| 35 | RL | Pave | IR3 | Bnk | 1 |
| 36 | RH | Pave | IR1 | HLS | 1 |
| 37 | RH | Pave | Reg | HLS | 1 |
| 38 | RH | Pave | IR2 | Bnk | 1 |
| 39 | RM | Pave | IR2 | Lvl | 1 |
| 40 | RM | Pave | IR2 | Bnk | 1 |
| 41 | RM | Pave | IR3 | Lvl | 1 |
| 42 | C (all) | Pave | Reg | HLS | 1 |
| 43 | C (all) | Pave | Reg | Low | 1 |
| 44 | I (all) | Pave | IR1 | Low | 1 |
| 45 | A (agr) | Pave | Reg | Lvl | 1 |
| 46 | A (agr) | Pave | Reg | Low | 1 |
| 47 | RL | Grvl | IR1 | HLS | 1 |
| 48 | RM | Grvl | IR1 | Lvl | 1 |
| 49 | RM | Grvl | IR2 | Bnk | 1 |
| 50 | C (all) | Grvl | Reg | Lvl | 1 |
| 51 | C (all) | Grvl | Reg | Low | 1 |
| 52 | I (all) | Grvl | Reg | Lvl | 1 |
| 53 | RH | Pave | IR1 | Bnk | 0 |
| 54 | RH | Pave | IR1 | Low | 0 |
| 55 | RH | Pave | Reg | Low | 0 |
| 56 | RH | Pave | IR2 | HLS | 0 |
| 57 | RH | Pave | IR2 | Low | 0 |
| 58 | RH | Pave | IR3 | Lvl | 0 |
| 59 | RH | Pave | IR3 | HLS | 0 |
| 60 | RH | Pave | IR3 | Bnk | 0 |
| 61 | RH | Pave | IR3 | Low | 0 |
| 62 | FV | Pave | IR1 | HLS | 0 |
| 63 | FV | Pave | IR1 | Bnk | 0 |
| 64 | FV | Pave | IR1 | Low | 0 |
| 65 | FV | Pave | Reg | HLS | 0 |
| 66 | FV | Pave | Reg | Bnk | 0 |
| 67 | FV | Pave | Reg | Low | 0 |
| 68 | FV | Pave | IR2 | HLS | 0 |
| 69 | FV | Pave | IR2 | Bnk | 0 |
| 70 | FV | Pave | IR2 | Low | 0 |
| 71 | FV | Pave | IR3 | Lvl | 0 |
| 72 | FV | Pave | IR3 | HLS | 0 |
| 73 | FV | Pave | IR3 | Bnk | 0 |
| 74 | FV | Pave | IR3 | Low | 0 |
| 75 | RM | Pave | IR1 | Low | 0 |
| 76 | RM | Pave | IR2 | HLS | 0 |
| 77 | RM | Pave | IR2 | Low | 0 |
| 78 | RM | Pave | IR3 | HLS | 0 |
| 79 | RM | Pave | IR3 | Low | 0 |
| 80 | C (all) | Pave | IR1 | HLS | 0 |
| 81 | C (all) | Pave | IR1 | Bnk | 0 |
| 82 | C (all) | Pave | IR1 | Low | 0 |
| 83 | C (all) | Pave | Reg | Bnk | 0 |
| 84 | C (all) | Pave | IR2 | Lvl | 0 |
| 85 | C (all) | Pave | IR2 | HLS | 0 |
| 86 | C (all) | Pave | IR2 | Bnk | 0 |
| 87 | C (all) | Pave | IR2 | Low | 0 |
| 88 | C (all) | Pave | IR3 | Lvl | 0 |
| 89 | C (all) | Pave | IR3 | HLS | 0 |
| 90 | C (all) | Pave | IR3 | Bnk | 0 |
| 91 | C (all) | Pave | IR3 | Low | 0 |
| 92 | I (all) | Pave | IR1 | Lvl | 0 |
| 93 | I (all) | Pave | IR1 | HLS | 0 |
| 94 | I (all) | Pave | IR1 | Bnk | 0 |
| 95 | I (all) | Pave | Reg | Lvl | 0 |
| 96 | I (all) | Pave | Reg | HLS | 0 |
| 97 | I (all) | Pave | Reg | Bnk | 0 |
| 98 | I (all) | Pave | Reg | Low | 0 |
| 99 | I (all) | Pave | IR2 | Lvl | 0 |
| 100 | I (all) | Pave | IR2 | HLS | 0 |
| 101 | I (all) | Pave | IR2 | Bnk | 0 |
| 102 | I (all) | Pave | IR2 | Low | 0 |
| 103 | I (all) | Pave | IR3 | Lvl | 0 |
| 104 | I (all) | Pave | IR3 | HLS | 0 |
| 105 | I (all) | Pave | IR3 | Bnk | 0 |
| 106 | I (all) | Pave | IR3 | Low | 0 |
| 107 | A (agr) | Pave | IR1 | Lvl | 0 |
| 108 | A (agr) | Pave | IR1 | HLS | 0 |
| 109 | A (agr) | Pave | IR1 | Bnk | 0 |
| 110 | A (agr) | Pave | IR1 | Low | 0 |
| 111 | A (agr) | Pave | Reg | HLS | 0 |
| 112 | A (agr) | Pave | Reg | Bnk | 0 |
| 113 | A (agr) | Pave | IR2 | Lvl | 0 |
| 114 | A (agr) | Pave | IR2 | HLS | 0 |
| 115 | A (agr) | Pave | IR2 | Bnk | 0 |
| 116 | A (agr) | Pave | IR2 | Low | 0 |
| 117 | A (agr) | Pave | IR3 | Lvl | 0 |
| 118 | A (agr) | Pave | IR3 | HLS | 0 |
| 119 | A (agr) | Pave | IR3 | Bnk | 0 |
| 120 | A (agr) | Pave | IR3 | Low | 0 |
| 121 | RL | Grvl | IR1 | Lvl | 0 |
| 122 | RL | Grvl | IR1 | Bnk | 0 |
| 123 | RL | Grvl | IR1 | Low | 0 |
| 124 | RL | Grvl | Reg | HLS | 0 |
| 125 | RL | Grvl | Reg | Bnk | 0 |
| 126 | RL | Grvl | Reg | Low | 0 |
| 127 | RL | Grvl | IR2 | Lvl | 0 |
| 128 | RL | Grvl | IR2 | HLS | 0 |
| 129 | RL | Grvl | IR2 | Bnk | 0 |
| 130 | RL | Grvl | IR2 | Low | 0 |
| 131 | RL | Grvl | IR3 | Lvl | 0 |
| 132 | RL | Grvl | IR3 | HLS | 0 |
| 133 | RL | Grvl | IR3 | Bnk | 0 |
| 134 | RL | Grvl | IR3 | Low | 0 |
| 135 | RH | Grvl | IR1 | Lvl | 0 |
| 136 | RH | Grvl | IR1 | HLS | 0 |
| 137 | RH | Grvl | IR1 | Bnk | 0 |
| 138 | RH | Grvl | IR1 | Low | 0 |
| 139 | RH | Grvl | Reg | Lvl | 0 |
| 140 | RH | Grvl | Reg | HLS | 0 |
| 141 | RH | Grvl | Reg | Bnk | 0 |
| 142 | RH | Grvl | Reg | Low | 0 |
| 143 | RH | Grvl | IR2 | Lvl | 0 |
| 144 | RH | Grvl | IR2 | HLS | 0 |
| 145 | RH | Grvl | IR2 | Bnk | 0 |
| 146 | RH | Grvl | IR2 | Low | 0 |
| 147 | RH | Grvl | IR3 | Lvl | 0 |
| 148 | RH | Grvl | IR3 | HLS | 0 |
| 149 | RH | Grvl | IR3 | Bnk | 0 |
| 150 | RH | Grvl | IR3 | Low | 0 |
| 151 | FV | Grvl | IR1 | Lvl | 0 |
| 152 | FV | Grvl | IR1 | HLS | 0 |
| 153 | FV | Grvl | IR1 | Bnk | 0 |
| 154 | FV | Grvl | IR1 | Low | 0 |
| 155 | FV | Grvl | Reg | Lvl | 0 |
| 156 | FV | Grvl | Reg | HLS | 0 |
| 157 | FV | Grvl | Reg | Bnk | 0 |
| 158 | FV | Grvl | Reg | Low | 0 |
| 159 | FV | Grvl | IR2 | Lvl | 0 |
| 160 | FV | Grvl | IR2 | HLS | 0 |
| 161 | FV | Grvl | IR2 | Bnk | 0 |
| 162 | FV | Grvl | IR2 | Low | 0 |
| 163 | FV | Grvl | IR3 | Lvl | 0 |
| 164 | FV | Grvl | IR3 | HLS | 0 |
| 165 | FV | Grvl | IR3 | Bnk | 0 |
| 166 | FV | Grvl | IR3 | Low | 0 |
| 167 | RM | Grvl | IR1 | HLS | 0 |
| 168 | RM | Grvl | IR1 | Bnk | 0 |
| 169 | RM | Grvl | IR1 | Low | 0 |
| 170 | RM | Grvl | Reg | Lvl | 0 |
| 171 | RM | Grvl | Reg | HLS | 0 |
| 172 | RM | Grvl | Reg | Bnk | 0 |
| 173 | RM | Grvl | Reg | Low | 0 |
| 174 | RM | Grvl | IR2 | Lvl | 0 |
| 175 | RM | Grvl | IR2 | HLS | 0 |
| 176 | RM | Grvl | IR2 | Low | 0 |
| 177 | RM | Grvl | IR3 | Lvl | 0 |
| 178 | RM | Grvl | IR3 | HLS | 0 |
| 179 | RM | Grvl | IR3 | Bnk | 0 |
| 180 | RM | Grvl | IR3 | Low | 0 |
| 181 | C (all) | Grvl | IR1 | Lvl | 0 |
| 182 | C (all) | Grvl | IR1 | HLS | 0 |
| 183 | C (all) | Grvl | IR1 | Bnk | 0 |
| 184 | C (all) | Grvl | IR1 | Low | 0 |
| 185 | C (all) | Grvl | Reg | HLS | 0 |
| 186 | C (all) | Grvl | IR2 | Lvl | 0 |
| 187 | C (all) | Grvl | IR2 | HLS | 0 |
| 188 | C (all) | Grvl | IR2 | Bnk | 0 |
| 189 | C (all) | Grvl | IR2 | Low | 0 |
| 190 | C (all) | Grvl | IR3 | Lvl | 0 |
| 191 | C (all) | Grvl | IR3 | HLS | 0 |
| 192 | C (all) | Grvl | IR3 | Bnk | 0 |
| 193 | C (all) | Grvl | IR3 | Low | 0 |
| 194 | I (all) | Grvl | IR1 | Lvl | 0 |
| 195 | I (all) | Grvl | IR1 | HLS | 0 |
| 196 | I (all) | Grvl | IR1 | Bnk | 0 |
| 197 | I (all) | Grvl | IR1 | Low | 0 |
| 198 | I (all) | Grvl | Reg | HLS | 0 |
| 199 | I (all) | Grvl | Reg | Bnk | 0 |
| 200 | I (all) | Grvl | Reg | Low | 0 |
| 201 | I (all) | Grvl | IR2 | Lvl | 0 |
| 202 | I (all) | Grvl | IR2 | HLS | 0 |
| 203 | I (all) | Grvl | IR2 | Bnk | 0 |
| 204 | I (all) | Grvl | IR2 | Low | 0 |
| 205 | I (all) | Grvl | IR3 | Lvl | 0 |
| 206 | I (all) | Grvl | IR3 | HLS | 0 |
| 207 | I (all) | Grvl | IR3 | Bnk | 0 |
| 208 | I (all) | Grvl | IR3 | Low | 0 |
| 209 | A (agr) | Grvl | IR1 | Lvl | 0 |
| 210 | A (agr) | Grvl | IR1 | HLS | 0 |
| 211 | A (agr) | Grvl | IR1 | Bnk | 0 |
| 212 | A (agr) | Grvl | IR1 | Low | 0 |
| 213 | A (agr) | Grvl | Reg | Lvl | 0 |
| 214 | A (agr) | Grvl | Reg | HLS | 0 |
| 215 | A (agr) | Grvl | Reg | Bnk | 0 |
| 216 | A (agr) | Grvl | Reg | Low | 0 |
| 217 | A (agr) | Grvl | IR2 | Lvl | 0 |
| 218 | A (agr) | Grvl | IR2 | HLS | 0 |
| 219 | A (agr) | Grvl | IR2 | Bnk | 0 |
| 220 | A (agr) | Grvl | IR2 | Low | 0 |
| 221 | A (agr) | Grvl | IR3 | Lvl | 0 |
| 222 | A (agr) | Grvl | IR3 | HLS | 0 |
| 223 | A (agr) | Grvl | IR3 | Bnk | 0 |
| 224 | A (agr) | Grvl | IR3 | Low | 0 |
| **Total** | **All** | **All** | **All** | **All** | **2,930** |

## 4. Frequency Concentration

### A. Highest-Frequency Combination

The most frequent combination is:

**MS Zoning: RL + Street: Pave + Lot Shape: Reg + Land Contour: Lvl**

It occurs **1,198 times**, representing **40.89%** of all houses.

### B. Top 10 Combinations

The following combinations are the first ten positions in the descending frequency table.

| Rank | MS Zoning | Street | Lot Shape | Land Contour | Count |
|---:|:---:|:---:|:---:|:---:|---:|
| 1 | RL | Pave | Reg | Lvl | 1,198 |
| 2 | RL | Pave | IR1 | Lvl | 775 |
| 3 | RM | Pave | Reg | Lvl | 398 |
| 4 | FV | Pave | Reg | Lvl | 96 |
| 5 | RL | Pave | IR1 | HLS | 68 |
| 6 | RL | Pave | Reg | Bnk | 53 |
| 7 | RL | Pave | IR2 | Lvl | 53 |
| 8 | FV | Pave | IR1 | Lvl | 39 |
| 9 | RL | Pave | IR1 | Bnk | 26 |
| 10 | RL | Pave | IR1 | Low | 26 |

### C. Cumulative Frequency

| Top N Combinations | Combined Count | Percentage of Dataset |
|---:|---:|---:|
| 1 | 1,198 | 40.89% |
| 2 | 1,973 | 67.34% |
| 3 | 2,371 | 80.92% |
| 5 | 2,535 | 86.52% |
| 10 | 2,732 | 93.24% |

The top 10 combinations contain 2,732 houses. The remaining 214 combinations contain 198 houses.

### D. Zero-Frequency Combinations

| Combination Status | Count |
|---|---:|
| Combinations with observations | 52 |
| Combinations without observations | 172 |
| **Total combinations** | **224** |

A zero means that no house in this dataset matches that exact four-feature combination. It does not mean that the combination is impossible in reality.

## 5. Individual Feature Frequency Analysis

Each feature was also examined independently to identify the frequency of its individual categories.

### A. MS Zoning

| Category | Count | Percentage |
|:---:|---:|---:|
| RL | 2,273 | 77.58% |
| RM | 462 | 15.77% |
| FV | 139 | 4.74% |
| RH | 27 | 0.92% |
| C (all) | 25 | 0.85% |
| I (all) | 2 | 0.07% |
| A (agr) | 2 | 0.07% |
| **Total** | **2,930** | **100%** |

### B. Street

| Category | Count | Percentage |
|:---:|---:|---:|
| Pave | 2,918 | 99.59% |
| Grvl | 12 | 0.41% |
| **Total** | **2,930** | **100%** |

### C. Lot Shape

| Category | Count | Percentage |
|:---:|---:|---:|
| Reg | 1,859 | 63.45% |
| IR1 | 979 | 33.41% |
| IR2 | 76 | 2.59% |
| IR3 | 16 | 0.55% |
| **Total** | **2,930** | **100%** |

### D. Land Contour

| Category | Count | Percentage |
|:---:|---:|---:|
| Lvl | 2,633 | 89.86% |
| HLS | 120 | 4.10% |
| Bnk | 117 | 3.99% |
| Low | 60 | 2.05% |
| **Total** | **2,930** | **100%** |

### E. Total Observations Per Feature

| Feature | Count Total |
|---|---:|
| MS Zoning | 2,930 |
| Street | 2,930 |
| Lot Shape | 2,930 |
| Land Contour | 2,930 |

Each feature contains 2,930 observations because all four features describe the same houses.


| Group | Combined Count | Percentage |
|---|---:|---:|
| Top 5 combinations | 2,535 | 86.52% |
| Remaining 219 combinations | 395 | 13.48% |
| **Total** | **2,930** | **100%** |

The pie chart shows that the five most frequent combinations account for 86.52% of the entire dataset.

## 7. Main Findings

1. **Dominant combination:** `RL + Pave + Reg + Lvl` occurs 1,198 times.
2. **High concentration:** The top five combinations account for 86.52% of all houses.
3. **Top 10 concentration:** The top ten combinations account for 93.24% of all houses.
4. **Sparse combination space:** Only 52 of the 224 possible combinations have non-zero frequencies.
5. **Zero-frequency combinations:** 172 possible combinations have no observations.
6. **Dominant individual categories:** RL, Pave, Reg, and Lvl are the most frequent categories in their respective features.

## 8. Conclusion

The analysis reveals a highly uneven distribution across the 224 possible combinations of four categorical features.

A small number of combinations account for most of the observations, while many possible combinations have zero frequency.

The strongest observed combination is:

**RL + Pave + Reg + Lvl = 1,198 houses (40.89%).**

This analysis identifies the most frequent, rare, and absent categorical combinations in the Ames Housing dataset. These are observed frequency patterns; further statistical testing would be needed to establish whether particular features have statistically significant associations.

    

Here is your complete dataset rewritten with corrected spelling, formatting, feature names, tables, and analysis structure. I have also corrected the Land Slope values.

# **Stage 2 Data Analysis: Categorical Combination Frequencies**

## **1. Feature Information**

The four categorical features being analysed are:

1. Utilities
2. Lot Config
3. Land Slope
4. Neighborhood

**Frequency measurement:** `Size`

The selected population was filtered using the following conditions:

- MSZoning = RL
- Street = Pave
- LotShape = Reg
- LandContour = Lvl

These are selection conditions, not features in the combination analysis.

## **2. Complete Dataset**

| #  | Utilities | Lot Config | Land Slope | Neighborhood | Size |
| -- | --------- | ---------- | ---------- | ------------ | ---- |
| 1  | AllPub    | Corner     | Gtl        | NAmes        | 63   |
| 2  | AllPub    | Corner     | Gtl        | Gilbert      | 2    |
| 3  | AllPub    | Corner     | Gtl        | StoneBr      | 1    |
| 4  | AllPub    | Corner     | Gtl        | NWAmes       | 4    |
| 5  | AllPub    | Corner     | Gtl        | Somerst      | 3    |
| 6  | AllPub    | Corner     | Gtl        | NPkVill      | 1    |
| 7  | AllPub    | Corner     | Gtl        | NridgHt      | 11   |
| 8  | AllPub    | Corner     | Gtl        | NoRidge      | 4    |
| 9  | AllPub    | Corner     | Gtl        | SawyerW      | 7    |
| 10 | AllPub    | Corner     | Gtl        | Sawyer       | 18   |
| 11 | AllPub    | Corner     | Gtl        | BrkSide      | 2    |
| 12 | AllPub    | Corner     | Gtl        | OldTown      | 12   |
| 13 | AllPub    | Corner     | Gtl        | ClearCr      | 3    |
| 14 | AllPub    | Corner     | Gtl        | SWISU        | 5    |
| 15 | AllPub    | Corner     | Gtl        | Edwards      | 20   |
| 16 | AllPub    | Corner     | Gtl        | CollgCr      | 21   |
| 17 | AllPub    | Corner     | Gtl        | Crawfor      | 4    |
| 18 | AllPub    | Corner     | Gtl        | Mitchel      | 6    |
| 19 | AllPub    | Corner     | Gtl        | Timber       | 4    |
| 20 | AllPub    | Corner     | Sev        | OldTown      | 1    |
| 21 | AllPub    | Inside     | Gtl        | NAmes        | 231  |
| 22 | AllPub    | Inside     | Gtl        | Gilbert      | 29   |
| 23 | AllPub    | Inside     | Gtl        | StoneBr      | 4    |
| 24 | AllPub    | Inside     | Gtl        | NWAmes       | 67   |
| 25 | AllPub    | Inside     | Gtl        | Somerst      | 23   |
| 26 | AllPub    | Inside     | Gtl        | NPkVill      | 13   |
| 27 | AllPub    | Inside     | Gtl        | NridgHt      | 65   |
| 28 | AllPub    | Inside     | Gtl        | Blmngtn      | 25   |
| 29 | AllPub    | Inside     | Gtl        | NoRidge      | 16   |
| 30 | AllPub    | Inside     | Gtl        | SawyerW      | 58   |
| 31 | AllPub    | Inside     | Gtl        | Sawyer       | 62   |
| 32 | AllPub    | Inside     | Gtl        | BrkSide      | 18   |
| 33 | AllPub    | Inside     | Gtl        | OldTown      | 25   |
| 34 | AllPub    | Inside     | Gtl        | ClearCr      | 8    |
| 35 | AllPub    | Inside     | Gtl        | SWISU        | 17   |
| 36 | AllPub    | Inside     | Gtl        | Edwards      | 101  |
| 37 | AllPub    | Inside     | Gtl        | CollgCr      | 96   |
| 38 | AllPub    | Inside     | Gtl        | Crawfor      | 26   |
| 39 | AllPub    | Inside     | Gtl        | Mitchel      | 43   |
| 40 | AllPub    | Inside     | Gtl        | Timber       | 15   |
| 41 | AllPub    | Inside     | Gtl        | Veenker      | 4    |
| 42 | AllPub    | Inside     | Mod        | NAmes        | 3    |
| 43 | AllPub    | Inside     | Mod        | ClearCr      | 1    |
| 44 | AllPub    | Inside     | Mod        | Edwards      | 4    |
| 45 | AllPub    | Inside     | Mod        | CollgCr      | 1    |
| 46 | AllPub    | Inside     | Mod        | Mitchel      | 4    |
| 47 | AllPub    | Inside     | Sev        | NAmes        | 1    |
| 48 | AllPub    | CulDSac    | Gtl        | NWAmes       | 1    |
| 49 | AllPub    | CulDSac    | Gtl        | Timber       | 1    |
| 50 | AllPub    | FR2        | Gtl        | NAmes        | 11   |
| 51 | AllPub    | FR2        | Gtl        | NWAmes       | 1    |
| 52 | AllPub    | FR2        | Gtl        | Somerst      | 2    |
| 53 | AllPub    | FR2        | Gtl        | NPkVill      | 7    |
| 54 | AllPub    | FR2        | Gtl        | NridgHt      | 3    |
| 55 | AllPub    | FR2        | Gtl        | NoRidge      | 2    |
| 56 | AllPub    | FR2        | Gtl        | SawyerW      | 1    |
| 57 | AllPub    | FR2        | Gtl        | Sawyer       | 2    |
| 58 | AllPub    | FR2        | Gtl        | Edwards      | 2    |
| 59 | AllPub    | FR2        | Gtl        | CollgCr      | 6    |
| 60 | AllPub    | FR2        | Gtl        | Mitchel      | 1    |
| 61 | AllPub    | FR2        | Gtl        | Veenker      | 2    |
| 62 | AllPub    | FR3        | Gtl        | Gilbert      | 1    |
| 63 | AllPub    | FR3        | Gtl        | NridgHt      | 1    |
| 64 | AllPub    | FR3        | Gtl        | Sawyer       | 1    |
| 65 | AllPub    | FR3        | Gtl        | CollgCr      | 1    |

## **3. Analysis Method**

The analysis examines the frequency of each combination of four categorical features:

\\[ Utilities + LotConfig + LandSlope + Neighborhood \\]

Each record represents a unique categorical combination.

The `Size` value represents the number of houses associated with that combination.

## **4. Highest-Frequency Combinations**

| Rank | Utilities | Lot Config | Land Slope | Neighborhood | Size |
| ---- | --------- | ---------- | ---------- | ------------ | ---- |
| 1    | AllPub    | Inside     | Gtl        | NAmes        | 231  |
| 2    | AllPub    | Inside     | Gtl        | Edwards      | 101  |
| 3    | AllPub    | Inside     | Gtl        | CollgCr      | 96   |
| 4    | AllPub    | Inside     | Gtl        | NWAmes       | 67   |
| 5    | AllPub    | Inside     | Gtl        | NridgHt      | 65   |
| 6    | AllPub    | Corner     | Gtl        | NAmes        | 63   |
| 7    | AllPub    | Inside     | Gtl        | Sawyer       | 62   |
| 8    | AllPub    | Inside     | Gtl        | SawyerW      | 58   |
| 9    | AllPub    | Inside     | Gtl        | Mitchel      | 43   |
| 10   | AllPub    | Inside     | Gtl        | Gilbert      | 29   |

## **5. Frequency Analysis**

The highest-frequency combination is:

- Utilities: AllPub
- Lot Config: Inside
- Land Slope: Gtl
- Neighborhood: NAmes
- Size: 231

The ten highest-frequency combinations represent:

\\[ 231+101+96+67+65+63+62+58+43+29=815 \\]

Total population:

\\[ N=1198 \\]

Percentage represented by the ten highest-frequency combinations:

\\[ \frac{815}{1198}\times100=68.03\\% \\]

Therefore, the ten highest-frequency combinations account for approximately **68.03%** of the selected population.

## **6. Observations**

**Observation 1 — Utilities**

Only one Utilities category appears in the selected population.

| Utilities category | Frequency |
| ------------------ | --------- |
| AllPub             | 1198      |
| NoSeWa             | 0         |
| NoSewr             | 0         |
| ELO                | 0         |

The other categories have zero observations in this filtered population. This does not mean they have zero observations in the original dataset.

**Observation 2 — Lot Config**

Five Lot Config categories appear:

- Corner
- Inside
- CulDSac
- FR2
- FR3

**Observation 3 — Land Slope**

Three Land Slope categories appear:

- Gtl
- Mod
- Sev

The Gtl category accounts for most of the supplied combinations.

**Observation 4 — Neighborhood**

Multiple Neighborhood categories appear in the selected population. Their frequencies vary depending on the Lot Config and Land Slope combinations.

**Observation 5 — Highest-frequency combination**

The combination of AllPub, Inside, Gtl and NAmes has the largest individual frequency, with 231 houses.

**Observation 6 — Frequency concentration**

The ten highest-frequency combinations account for 815 out of 1,198 houses, representing approximately 68.03% of the population.




# **Stage 3 — Data Analysis: Categorical Combination Frequencies**

## **1. Feature Information**

The four categorical features being analysed are:

1. Condition 1
2. Condition 2
3. Bldg Type
4. House Style

**Frequency measurement:** `Size`

The selected population was filtered using the following conditions:

- MSZoning = RL
- Street = Pave
- LotShape = Reg
- LandContour = Lvl
- Utilities = AllPub
- LotConfig = Inside
- LandSlope = Gtl
- Neighborhood = NAmes

These are selection conditions, not features in the combination analysis.

## **2. Complete Dataset**

| #  | Condition 1 | Condition 2 | Bldg Type | House Style | Size |
| -- | ----------- | ----------- | --------- | ----------- | ---- |
| 1  | Norm        | Norm        | 1Fam      | 1Story      | 144  |
| 2  | Norm        | Norm        | 1Fam      | 2Story      | 8    |
| 3  | Norm        | Norm        | 1Fam      | 1.5Fin      | 12   |
| 4  | Norm        | Norm        | 1Fam      | SFoyer      | 2    |
| 5  | Norm        | Norm        | 1Fam      | SLvl        | 16   |
| 6  | Norm        | Norm        | 1Fam      | 1.5Unf      | 2    |
| 7  | Norm        | Norm        | Duplex    | 1Story      | 7    |
| 8  | Norm        | Norm        | Duplex    | SLvl        | 1    |
| 9  | Norm        | Norm        | 2fmCon    | 1Story      | 1    |
| 10 | Norm        | Norm        | 2fmCon    | SLvl        | 1    |
| 11 | Feedr       | Norm        | 1Fam      | 1Story      | 8    |
| 12 | Feedr       | Norm        | 1Fam      | 2Story      | 2    |
| 13 | Feedr       | Norm        | 1Fam      | 1.5Fin      | 1    |
| 14 | Feedr       | Norm        | 1Fam      | SFoyer      | 2    |
| 15 | PosN        | Norm        | 1Fam      | 1Story      | 3    |
| 16 | PosN        | Norm        | 1Fam      | 2Story      | 3    |

## **3. Analysis Method**

The analysis examines the frequency of each combination of four categorical features:

$$  Condition1 + Condition2 + BldgType + HouseStyle $$

Each record represents a unique categorical combination.

The `Size` value represents the number of houses associated with that combination.

## **4. Highest-Frequency Combinations**

| Rank | Condition 1 | Condition 2 | Bldg Type | House Style | Size |
| ---- | ----------- | ----------- | --------- | ----------- | ---- |
| 1    | Norm        | Norm        | 1Fam      | 1Story      | 144  |
| 2    | Norm        | Norm        | 1Fam      | SLvl        | 16   |
| 3    | Norm        | Norm        | 1Fam      | 1.5Fin      | 12   |
| 4    | Norm        | Norm        | 1Fam      | 2Story      | 8    |
| 5    | Feedr       | Norm        | 1Fam      | 1Story      | 8    |
| 6    | Norm        | Norm        | Duplex    | 1Story      | 7    |
| 7    | PosN        | Norm        | 1Fam      | 1Story      | 3    |
| 8    | PosN        | Norm        | 1Fam      | 2Story      | 3    |
| 9    | Norm        | Norm        | 1Fam      | SFoyer      | 2    |
| 10   | Norm        | Norm        | 1Fam      | 1.5Unf      | 2    |

## **5. Frequency Analysis**

The highest-frequency combination is:

- Condition 1: Norm
- Condition 2: Norm
- Bldg Type: 1Fam
- House Style: 1Story
- Size: **144**

The ten highest-frequency combinations represent:

$$144 + 16 + 12 + 8 + 8 + 7 + 3 + 3 + 2 + 2 = 205$$

Total population:

$$ N=213 $$

Percentage represented by the ten highest-frequency combinations:

$$\frac{205}{213} \times 100 \approx 96.24\%$$


Therefore, the ten highest-frequency combinations account for approximately **96.24%** of the houses represented by the supplied records.

## **6. Observations**

**Observation 1 — Condition 1**

Three categories appear in the supplied records:

- Norm
- Feedr
- PosN

**Observation 2 — Condition 2**

Only one category appears:

\- Norm

**Observation 3 — Bldg Type**

Three building types appear:

- 1Fam
- Duplex
- 2fmCon

**Observation 4 — House Style**

Six house styles appear:

- 1Story
- 2Story
- 1.5Fin
- SFoyer
- SLvl
- 1.5Unf

**Observation 5 — Highest-frequency combination**

The combination Norm + Norm + 1Fam + 1Story has the largest individual frequency, with 144 houses.

**Observation 6 — Frequency concentration**

The ten highest-frequency combinations account for 205 out of 213 houses, approximately 96.24%.

