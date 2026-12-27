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

# Pattern Discovery: Categorical Feature Combinations

**Dataset:** Ames Housing
**Features:** Street, MS Zoning, Lot Shape, Land Contour
**Analysis Type:** Categorical Combination Frequency Analysis
**Identified Structure:** Highly Uneven Frequency Distribution

## 1. Feature Information

I examined four categorical features:

| Feature      | Categories                                | Total Categories |
| ------------ | ----------------------------------------- | ---------------: |
| Street       | Pave, Grvl                                |                2 |
| MS Zoning    | RL, RH, FV, RM, C (all), I (all), A (agr) |                7 |
| Lot Shape    | IR1, Reg, IR2, IR3                        |                4 |
| Land Contour | Lvl, HLS, Bnk, Low                        |                4 |

Total possible combinations:

[
2  \* times 7  \* times 4 \* times 4 = 224
]

## 2. Analysis Method

I generated all possible combinations of the four categorical features and calculated the number of houses belonging to each combination.

The combinations are sorted by `Count Total` in descending order. Combinations with zero observations are retained.



## 3. Categorical Combination Frequency Table

|   Street  | MS Zoning | Lot Shape | Land Contour | Count Total |
| :-------: | :-------: | :-------: | :----------: | ----------: |
|    Pave   |     RL    |    Reg    |      Lvl     |       1,198 |
|    Pave   |     RL    |    IR1    |      Lvl     |         775 |
|    Pave   |     RM    |    Reg    |      Lvl     |         398 |
|    Pave   |     FV    |    Reg    |      Lvl     |          96 |
|    Pave   |     RL    |    IR1    |      HLS     |          68 |
|    Pave   |     RL    |    Reg    |      Bnk     |          53 |
|    Pave   |     RL    |    IR2    |      Lvl     |          53 |
|    Pave   |     FV    |    IR1    |      Lvl     |          39 |
|    Pave   |     RL    |    IR1    |      Bnk     |          26 |
|    Pave   |     RL    |    IR1    |      Low     |          26 |
|    Pave   |     RL    |    Reg    |      HLS     |          25 |
|    Pave   |     RL    |    Reg    |      Low     |          19 |
|    Pave   |     RM    |    Reg    |      Bnk     |          16 |
|    Pave   |  C (all)  |    Reg    |      Lvl     |          16 |
|    Pave   |     RH    |    Reg    |      Lvl     |          14 |
|    Pave   |     RM    |    IR1    |      Lvl     |          14 |
|    Pave   |     RM    |    IR1    |      HLS     |          13 |
|    Pave   |     RL    |    IR3    |      Lvl     |           9 |
|    Pave   |     RM    |    IR1    |      Bnk     |           8 |
|    Pave   |     RL    |    IR2    |      Low     |           7 |
|    Pave   |     RL    |    IR2    |      HLS     |           5 |
|    Pave   |     RH    |    IR1    |      Lvl     |           4 |
|    Pave   |     RH    |    Reg    |      Bnk     |           4 |
|    Pave   |     FV    |    IR2    |      Lvl     |           4 |
|    Pave   |     RM    |    Reg    |      HLS     |           4 |
|    Grvl   |     RL    |    Reg    |      Lvl     |           3 |
|    Grvl   |  C (all)  |    Reg    |      Bnk     |           3 |
|    Pave   |     RL    |    IR3    |      Low     |           2 |
|    Pave   |     RH    |    IR2    |      Lvl     |           2 |
|    Pave   |     RM    |    Reg    |      Low     |           2 |
|    Pave   |     RM    |    IR3    |      Bnk     |           2 |
|    Pave   |  C (all)  |    IR1    |      Lvl     |           2 |
|    Pave   |     RL    |    IR2    |      Bnk     |           1 |
|    Pave   |     RL    |    IR3    |      HLS     |           1 |
|    Pave   |     RL    |    IR3    |      Bnk     |           1 |
|    Pave   |     RH    |    IR1    |      HLS     |           1 |
|    Pave   |     RH    |    Reg    |      HLS     |           1 |
|    Pave   |     RH    |    IR2    |      Bnk     |           1 |
|    Pave   |     RM    |    IR2    |      Lvl     |           1 |
|    Pave   |     RM    |    IR2    |      Bnk     |           1 |
|    Pave   |     RM    |    IR3    |      Lvl     |           1 |
|    Pave   |  C (all)  |    Reg    |      HLS     |           1 |
|    Pave   |  C (all)  |    Reg    |      Low     |           1 |
|    Pave   |  I (all)  |    IR1    |      Low     |           1 |
|    Pave   |  A (agr)  |    Reg    |      Lvl     |           1 |
|    Pave   |  A (agr)  |    Reg    |      Low     |           1 |
|    Grvl   |     RL    |    IR1    |      HLS     |           1 |
|    Grvl   |     RM    |    IR1    |      Lvl     |           1 |
|    Grvl   |     RM    |    IR2    |      Bnk     |           1 |
|    Grvl   |  C (all)  |    Reg    |      Lvl     |           1 |
|    Grvl   |  C (all)  |    Reg    |      Low     |           1 |
|    Grvl   |  I (all)  |    Reg    |      Lvl     |           1 |
|    Pave   |     RH    |    IR1    |      Bnk     |           0 |
|    Pave   |     RH    |    IR1    |      Low     |           0 |
|    Pave   |     RH    |    Reg    |      Low     |           0 |
|    Pave   |     RH    |    IR2    |      HLS     |           0 |
|    Pave   |     RH    |    IR2    |      Low     |           0 |
|    Pave   |     RH    |    IR3    |      Lvl     |           0 |
|    Pave   |     RH    |    IR3    |      HLS     |           0 |
|    Pave   |     RH    |    IR3    |      Bnk     |           0 |
|    Pave   |     RH    |    IR3    |      Low     |           0 |
|    Pave   |     FV    |    IR1    |      HLS     |           0 |
|    Pave   |     FV    |    IR1    |      Bnk     |           0 |
|    Pave   |     FV    |    IR1    |      Low     |           0 |
|    Pave   |     FV    |    Reg    |      HLS     |           0 |
|    Pave   |     FV    |    Reg    |      Bnk     |           0 |
|    Pave   |     FV    |    Reg    |      Low     |           0 |
|    Pave   |     FV    |    IR2    |      HLS     |           0 |
|    Pave   |     FV    |    IR2    |      Bnk     |           0 |
|    Pave   |     FV    |    IR2    |      Low     |           0 |
|    Pave   |     FV    |    IR3    |      Lvl     |           0 |
|    Pave   |     FV    |    IR3    |      HLS     |           0 |
|    Pave   |     FV    |    IR3    |      Bnk     |           0 |
|    Pave   |     FV    |    IR3    |      Low     |           0 |
|    Pave   |     RM    |    IR1    |      Low     |           0 |
|    Pave   |     RM    |    IR2    |      HLS     |           0 |
|    Pave   |     RM    |    IR2    |      Low     |           0 |
|    Pave   |     RM    |    IR3    |      HLS     |           0 |
|    Pave   |     RM    |    IR3    |      Low     |           0 |
|    Pave   |  C (all)  |    IR1    |      HLS     |           0 |
|    Pave   |  C (all)  |    IR1    |      Bnk     |           0 |
|    Pave   |  C (all)  |    IR1    |      Low     |           0 |
|    Pave   |  C (all)  |    Reg    |      Bnk     |           0 |
|    Pave   |  C (all)  |    IR2    |      Lvl     |           0 |
|    Pave   |  C (all)  |    IR2    |      HLS     |           0 |
|    Pave   |  C (all)  |    IR2    |      Bnk     |           0 |
|    Pave   |  C (all)  |    IR2    |      Low     |           0 |
|    Pave   |  C (all)  |    IR3    |      Lvl     |           0 |
|    Pave   |  C (all)  |    IR3    |      HLS     |           0 |
|    Pave   |  C (all)  |    IR3    |      Bnk     |           0 |
|    Pave   |  C (all)  |    IR3    |      Low     |           0 |
|    Pave   |  I (all)  |    IR1    |      Lvl     |           0 |
|    Pave   |  I (all)  |    IR1    |      HLS     |           0 |
|    Pave   |  I (all)  |    IR1    |      Bnk     |           0 |
|    Pave   |  I (all)  |    Reg    |      Lvl     |           0 |
|    Pave   |  I (all)  |    Reg    |      HLS     |           0 |
|    Pave   |  I (all)  |    Reg    |      Bnk     |           0 |
|    Pave   |  I (all)  |    Reg    |      Low     |           0 |
|    Pave   |  I (all)  |    IR2    |      Lvl     |           0 |
|    Pave   |  I (all)  |    IR2    |      HLS     |           0 |
|    Pave   |  I (all)  |    IR2    |      Bnk     |           0 |
|    Pave   |  I (all)  |    IR2    |      Low     |           0 |
|    Pave   |  I (all)  |    IR3    |      Lvl     |           0 |
|    Pave   |  I (all)  |    IR3    |      HLS     |           0 |
|    Pave   |  I (all)  |    IR3    |      Bnk     |           0 |
|    Pave   |  I (all)  |    IR3    |      Low     |           0 |
|    Pave   |  A (agr)  |    IR1    |      Lvl     |           0 |
|    Pave   |  A (agr)  |    IR1    |      HLS     |           0 |
|    Pave   |  A (agr)  |    IR1    |      Bnk     |           0 |
|    Pave   |  A (agr)  |    IR1    |      Low     |           0 |
|    Pave   |  A (agr)  |    Reg    |      HLS     |           0 |
|    Pave   |  A (agr)  |    Reg    |      Bnk     |           0 |
|    Pave   |  A (agr)  |    IR2    |      Lvl     |           0 |
|    Pave   |  A (agr)  |    IR2    |      HLS     |           0 |
|    Pave   |  A (agr)  |    IR2    |      Bnk     |           0 |
|    Pave   |  A (agr)  |    IR2    |      Low     |           0 |
|    Pave   |  A (agr)  |    IR3    |      Lvl     |           0 |
|    Pave   |  A (agr)  |    IR3    |      HLS     |           0 |
|    Pave   |  A (agr)  |    IR3    |      Bnk     |           0 |
|    Pave   |  A (agr)  |    IR3    |      Low     |           0 |
|    Grvl   |     RL    |    IR1    |      Lvl     |           0 |
|    Grvl   |     RL    |    IR1    |      Bnk     |           0 |
|    Grvl   |     RL    |    IR1    |      Low     |           0 |
|    Grvl   |     RL    |    Reg    |      HLS     |           0 |
|    Grvl   |     RL    |    Reg    |      Bnk     |           0 |
|    Grvl   |     RL    |    Reg    |      Low     |           0 |
|    Grvl   |     RL    |    IR2    |      Lvl     |           0 |
|    Grvl   |     RL    |    IR2    |      HLS     |           0 |
|    Grvl   |     RL    |    IR2    |      Bnk     |           0 |
|    Grvl   |     RL    |    IR2    |      Low     |           0 |
|    Grvl   |     RL    |    IR3    |      Lvl     |           0 |
|    Grvl   |     RL    |    IR3    |      HLS     |           0 |
|    Grvl   |     RL    |    IR3    |      Bnk     |           0 |
|    Grvl   |     RL    |    IR3    |      Low     |           0 |
|    Grvl   |     RH    |    IR1    |      Lvl     |           0 |
|    Grvl   |     RH    |    IR1    |      HLS     |           0 |
|    Grvl   |     RH    |    IR1    |      Bnk     |           0 |
|    Grvl   |     RH    |    IR1    |      Low     |           0 |
|    Grvl   |     RH    |    Reg    |      Lvl     |           0 |
|    Grvl   |     RH    |    Reg    |      HLS     |           0 |
|    Grvl   |     RH    |    Reg    |      Bnk     |           0 |
|    Grvl   |     RH    |    Reg    |      Low     |           0 |
|    Grvl   |     RH    |    IR2    |      Lvl     |           0 |
|    Grvl   |     RH    |    IR2    |      HLS     |           0 |
|    Grvl   |     RH    |    IR2    |      Bnk     |           0 |
|    Grvl   |     RH    |    IR2    |      Low     |           0 |
|    Grvl   |     RH    |    IR3    |      Lvl     |           0 |
|    Grvl   |     RH    |    IR3    |      HLS     |           0 |
|    Grvl   |     RH    |    IR3    |      Bnk     |           0 |
|    Grvl   |     RH    |    IR3    |      Low     |           0 |
|    Grvl   |     FV    |    IR1    |      Lvl     |           0 |
|    Grvl   |     FV    |    IR1    |      HLS     |           0 |
|    Grvl   |     FV    |    IR1    |      Bnk     |           0 |
|    Grvl   |     FV    |    IR1    |      Low     |           0 |
|    Grvl   |     FV    |    Reg    |      Lvl     |           0 |
|    Grvl   |     FV    |    Reg    |      HLS     |           0 |
|    Grvl   |     FV    |    Reg    |      Bnk     |           0 |
|    Grvl   |     FV    |    Reg    |      Low     |           0 |
|    Grvl   |     FV    |    IR2    |      Lvl     |           0 |
|    Grvl   |     FV    |    IR2    |      HLS     |           0 |
|    Grvl   |     FV    |    IR2    |      Bnk     |           0 |
|    Grvl   |     FV    |    IR2    |      Low     |           0 |
|    Grvl   |     FV    |    IR3    |      Lvl     |           0 |
|    Grvl   |     FV    |    IR3    |      HLS     |           0 |
|    Grvl   |     FV    |    IR3    |      Bnk     |           0 |
|    Grvl   |     FV    |    IR3    |      Low     |           0 |
|    Grvl   |     RM    |    IR1    |      HLS     |           0 |
|    Grvl   |     RM    |    IR1    |      Bnk     |           0 |
|    Grvl   |     RM    |    IR1    |      Low     |           0 |
|    Grvl   |     RM    |    Reg    |      Lvl     |           0 |
|    Grvl   |     RM    |    Reg    |      HLS     |           0 |
|    Grvl   |     RM    |    Reg    |      Bnk     |           0 |
|    Grvl   |     RM    |    Reg    |      Low     |           0 |
|    Grvl   |     RM    |    IR2    |      Lvl     |           0 |
|    Grvl   |     RM    |    IR2    |      HLS     |           0 |
|    Grvl   |     RM    |    IR2    |      Low     |           0 |
|    Grvl   |     RM    |    IR3    |      Lvl     |           0 |
|    Grvl   |     RM    |    IR3    |      HLS     |           0 |
|    Grvl   |     RM    |    IR3    |      Bnk     |           0 |
|    Grvl   |     RM    |    IR3    |      Low     |           0 |
|    Grvl   |  C (all)  |    IR1    |      Lvl     |           0 |
|    Grvl   |  C (all)  |    IR1    |      HLS     |           0 |
|    Grvl   |  C (all)  |    IR1    |      Bnk     |           0 |
|    Grvl   |  C (all)  |    IR1    |      Low     |           0 |
|    Grvl   |  C (all)  |    Reg    |      HLS     |           0 |
|    Grvl   |  C (all)  |    IR2    |      Lvl     |           0 |
|    Grvl   |  C (all)  |    IR2    |      HLS     |           0 |
|    Grvl   |  C (all)  |    IR2    |      Bnk     |           0 |
|    Grvl   |  C (all)  |    IR2    |      Low     |           0 |
|    Grvl   |  C (all)  |    IR3    |      Lvl     |           0 |
|    Grvl   |  C (all)  |    IR3    |      HLS     |           0 |
|    Grvl   |  C (all)  |    IR3    |      Bnk     |           0 |
|    Grvl   |  C (all)  |    IR3    |      Low     |           0 |
|    Grvl   |  I (all)  |    IR1    |      Lvl     |           0 |
|    Grvl   |  I (all)  |    IR1    |      HLS     |           0 |
|    Grvl   |  I (all)  |    IR1    |      Bnk     |           0 |
|    Grvl   |  I (all)  |    IR1    |      Low     |           0 |
|    Grvl   |  I (all)  |    Reg    |      HLS     |           0 |
|    Grvl   |  I (all)  |    Reg    |      Bnk     |           0 |
|    Grvl   |  I (all)  |    Reg    |      Low     |           0 |
|    Grvl   |  I (all)  |    IR2    |      Lvl     |           0 |
|    Grvl   |  I (all)  |    IR2    |      HLS     |           0 |
|    Grvl   |  I (all)  |    IR2    |      Bnk     |           0 |
|    Grvl   |  I (all)  |    IR2    |      Low     |           0 |
|    Grvl   |  I (all)  |    IR3    |      Lvl     |           0 |
|    Grvl   |  I (all)  |    IR3    |      HLS     |           0 |
|    Grvl   |  I (all)  |    IR3    |      Bnk     |           0 |
|    Grvl   |  I (all)  |    IR3    |      Low     |           0 |
|    Grvl   |  A (agr)  |    IR1    |      Lvl     |           0 |
|    Grvl   |  A (agr)  |    IR1    |      HLS     |           0 |
|    Grvl   |  A (agr)  |    IR1    |      Bnk     |           0 |
|    Grvl   |  A (agr)  |    IR1    |      Low     |           0 |
|    Grvl   |  A (agr)  |    Reg    |      Lvl     |           0 |
|    Grvl   |  A (agr)  |    Reg    |      HLS     |           0 |
|    Grvl   |  A (agr)  |    Reg    |      Bnk     |           0 |
|    Grvl   |  A (agr)  |    Reg    |      Low     |           0 |
|    Grvl   |  A (agr)  |    IR2    |      Lvl     |           0 |
|    Grvl   |  A (agr)  |    IR2    |      HLS     |           0 |
|    Grvl   |  A (agr)  |    IR2    |      Bnk     |           0 |
|    Grvl   |  A (agr)  |    IR2    |      Low     |           0 |
|    Grvl   |  A (agr)  |    IR3    |      Lvl     |           0 |
|    Grvl   |  A (agr)  |    IR3    |      HLS     |           0 |
|    Grvl   |  A (agr)  |    IR3    |      Bnk     |           0 |
|    Grvl   |  A (agr)  |    IR3    |      Low     |           0 |
| **Total** |  **All**  |  **All**  |    **All**   |   **2,930** |

## 4. Major Observations

### A. Highest-Frequency Combination

The most frequent combination is `Pave + RL + Reg + Lvl`, with **1,198 houses**.

It represents **40.89%** of the complete dataset.

### B. Frequency Concentration

The combinations are ranked by `Count Total` in descending order. Rank 1 represents the most frequent combination.

**Top 10 Combinations**

| Rank | Street | MS Zoning | Lot Shape | Land Contour | Count |
|---:|:---:|:---:|:---:|:---:|---:|
| 1 | Pave | RL | Reg | Lvl | 1,198 |
| 2 | Pave | RL | IR1 | Lvl | 775 |
| 3 | Pave | RM | Reg | Lvl | 398 |
| 4 | Pave | FV | Reg | Lvl | 96 |
| 5 | Pave | RL | IR1 | HLS | 68 |
| 6 | Pave | RL | Reg | Bnk | 53 |
| 7 | Pave | RL | IR2 | Lvl | 53 |
| 8 | Pave | FV | IR1 | Lvl | 39 |
| 9 | Pave | RL | IR1 | Bnk | 26 |
| 10 | Pave | RL | IR1 | Low | 26 |

**Cumulative Frequency of Top Combinations**

| Top N Combinations | Combined Count | Percentage of Dataset |
|---:|---:|---:|
| 2 | 1,973 | 67.34% |
| 3 | 2,371 | 80.92% |
| 5 | 2,535 | 86.52% |
| 10 | 2,732 | 93.24% |

The top 10 combinations account for 93.24% of all 2,930 observations. This demonstrates that most observations are concentrated in a small number of categorical combinations.

### C. Zero-Frequency Combinations

| Combination Status      |   Count |
| ----------------------- | ------: |
| Non-zero combinations   |      52 |
| Zero-count combinations |     172 |
| **Total combinations**  | **224** |

Most possible combinations are not represented in the dataset.

### D. Pie Chart

The pie chart illustrates the frequency distribution of the top 10 categorical combinations and the remaining combinations.

![Screenshot](imag/Figure_20.png)


### Observation

The top 10 combinations account for 2,732 houses (93.24%).

The remaining 214 combinations account for 198 houses (6.76%).

The combination Pave + RL + Reg + Lvl alone accounts for 40.89% of the dataset.
