# Live presentation script: epaData Phase 2

About 8 to 10 minutes. **Bold lines in brackets are things to do on screen.** Everything else is what to say.
The numbers below are what the live app shows (Kentucky, West Virginia, Indiana, and Ohio, 2024–2025).

**Before class:** double-click `run_app.bat` about 5 minutes early. Wait until the window says "Dashboard data is ready", then open http://127.0.0.1:5000/dashboard once so the browser has Plotly loaded. Leave the slider at 0.

---

## 1. Opening (30 seconds)

**[Have the home page open.]**

"Hi everyone. Our project is epaData. In Phase 1 we built the database: you could upload EPA power plant data, search it, filter it, and export it.

In Phase 2 we turned it into an analysis tool. The question we wanted to answer is: **can we forecast how much CO₂ a power plant unit will emit tomorrow, using only its own recent history, and how sensitive is that forecast to changes in how the plant runs?**"

## 2. The data (1 minute)

**[Click Data Analytics in the nav bar.]**

"Our data comes from the EPA's CAMPD API. We pulled hourly emissions for every unit and rolled them up to one row per unit per day. For the live demo we're running four states, Kentucky, West Virginia, Indiana, and Ohio, for 2024 and 2025, which is about 270,000 unit-days. Our full run covered six states and about 700,000 rows, and our slides use that.

We also use the EPA's TRACI 2.2 factors to turn emissions into environmental impact numbers."

**[Change the State filter to KY.]**

"The page opens on the daily CAMPD dataset. Every filter at the top updates every number and chart on the page. The filters also go into the address bar, so you can bookmark or share a view."

**[Point at the URL, then set State back to All states.]**

## 3. Descriptive statistics (1 minute)

**[Point at the KPI tiles and the statistics table.]**

"Section A is our descriptive statistics: count, missing values, mean, median, variance, standard deviation, quartiles, and IQR for CO₂, SO₂, NOₓ, heat input, and gross load.

Two things to notice. First, the mean CO₂ is about 3,800 tons per unit-day but the median is only about 2,600, so the data is very skewed: a few big coal units dominate. Second, about half the rows have no CO₂. That's not an error. Those are days when a unit wasn't running. **We count them as missing, not as zero**, so they don't drag the averages down."

## 4. Two visualizations (2 minutes)

**[Scroll to Section B. Point at Emissions over time.]**

"First visualization: total daily CO₂ over two years. You can see it rise every summer and every winter. That's when electricity demand peaks, for air conditioning and heating, so plants burn more fuel."

**[Point at Heat input vs. CO₂.]**

"Second: heat input against CO₂. It's almost a perfect straight line. That's because the EPA actually **calculates** CO₂ from heat input. This matters for our model. If we gave the model today's heat input, it would basically be reading the answer. We'll come back to that."

**[Scroll to B2. Point at the indicator table and the box plot or histogram.]**

"We also calculate normalized indicators. West Virginia emits about 0.95 tons of CO₂ per megawatt-hour and Kentucky about 0.86, which fits two coal-heavy states. Ohio is lowest, about 0.6, because more of its power comes from natural gas. Heat rate runs from about 8 in Ohio to 9.5 in West Virginia, in mmBtu per megawatt-hour. If gross load is missing or zero, the ratio stays blank instead of turning into zero."

**[Optional, point at TRACI summary in Section B.]**

"TRACI converts the masses to kilograms and multiplies by the factor, giving global warming potential in kg CO₂ equivalent and acidification in kg SO₂ equivalent."

## 5. Models vs. a baseline (2 minutes)

**[Scroll to Section C. Make sure the State model box says KY.]**

"Section C is the prediction model. Following the professor's feedback, there's **one model per state, and state is not an input**. The same code trains every state.

The inputs are the unit's own history: yesterday's CO₂ and heat input, CO₂ from the same day last week, and the 7-day averages, plus day of week, month, and fuel.

We compare three models against a **baseline that just copies yesterday's value**:
- Ridge regression, which is linear
- Random Forest and Gradient Boosting, which are tree-based and non-linear

**[Point at the table.]**

We split by date: the first 80% of days train the model, and the last 20%, August through December 2025, test it. The model never sees those days.

In Kentucky the baseline's error, RMSE, is about **1,047 tons**. Random Forest gets it down to about **888**, roughly 15% better. Random Forest won on validation in almost every state, so it's the one we use.

**[Point at the gray italic 'same-day heat input' row.]**

This row is a reference, not a real model. If we add today's heat input, R² jumps to **0.998**. That looks perfect, but it's cheating: CO₂ is calculated from heat input. Our real model is honest, at an R² of about 0.94."

**[Point at the actual vs. forecast line chart.]**

"Here are the actual totals against the forecast for the test days. The forecast follows the real pattern closely."

## 6. What-if sensitivity (2 minutes)

**[Scroll to Section D.]**

"Section D is the what-if tool. It starts from a typical recent Kentucky unit-day. Its forecast is about **3,238 tons**."

**[Drag the slider to +10%.]**

"If yesterday's operating level goes up 10%, meaning more heat input and more CO₂ yesterday, the forecast rises to about **3,586 tons, plus 10.8%**. The sensitivity is about **1.17**, so a 1% change in the input moves the forecast about 1.2%.

**[Point at the curve.]** The curve shows the whole range from minus 50 to plus 50. The circle is the baseline. If an input goes outside the range the model trained on, that part turns red and we show a warning.

**[Point at the bar chart.]** This chart moves each input up and down 10% on its own. The 7-day average and yesterday's CO₂ matter most."

**[Scroll to Scenario comparison.]**

"We also have named scenarios: running 10% higher, cutting heat input 5%, a busy week, a high-efficiency week, and switching fuel. A busy week raises the forecast about 43%, and the efficiency scenario lowers it about 4%.

Some scenarios show zero change. **[Change the Model box to Ridge (linear).]** That's because tree models only react when an input crosses a cutoff they learned. With Ridge, the linear model, every scenario moves smoothly. For example, the fuel switch now lowers the forecast about 7%.

One important point: **this shows how the model responds, not real-world cause and effect.**"

**[Set the Model box back to Random Forest and the slider back to 0.]**

## 7. Exporting (15 seconds)

**[Click Export PNG on any chart, then Download data (JSON) on another.]**

"Every chart exports as an image, and every result downloads as JSON with the filters, units, definitions, and model details, so it can be reproduced."

## 8. Limitations (1 minute)

"A few limitations:
- We tested on one time period, so the scores could change with a different split.
- The forecast is for one unit for one day. Days when a unit was off are left out, so it doesn't predict restarts.
- Our data doesn't include unit type, pollution-control technology, or operating time, so we can't filter or compare by those.
- We also have an hourly upload and an annual-totals upload from Phase 1. They're a different granularity, so the page opens on the daily data. If you pick "All datasets", the annual totals show up as one big spike.
- The what-if tool changes one thing at a time, and in real life those inputs move together."

## 9. Close (15 seconds)

"So to sum up: we can forecast tomorrow's CO₂ about 15% better than just assuming tomorrow equals today, using only a unit's own history, without leaking the answer. And the what-if tool shows which parts of that history matter most. Thanks, we're happy to take questions."

---

## Likely questions

- **Why not use heat input from the same day?** CO₂ is calculated from it, so the model would just be reading the answer (R² 0.998). That's target leakage.
- **Why is the improvement only 15%?** Power plants are steady day to day, so "same as yesterday" is already a strong guess. Beating it at all on unseen future days is the honest test.
- **Why Random Forest?** It had the lowest error on the validation folds, which only use training days. We never picked a model using the test days.
- **Why separate models per state?** The professor asked that state not be an input. One model per state, with the same code, also lets each state's plants behave differently.
- **Why do some scenarios show 0%?** Tree models change in steps. Ridge shows a smooth response.
