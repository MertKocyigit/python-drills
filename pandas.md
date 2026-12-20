# pandas worksheet

Use the variables in [fixtures.py](fixtures.py). Run a single solution with `python -m pytest test_pandas.py -k task_01`. Each answer includes a reference value.

## Tables and indexing

1. Return orders dimensions.

   <details><summary>Solution 01</summary>

   ```python
   orders.shape
   # Expected: (5,4)
   ```

   </details>

2. Names of the first two columns.

   <details><summary>Solution 02</summary>

   ```python
   orders.columns[:2].tolist()
   # Expected: ["id","city"]
   ```

   </details>

3. Get the price at index 2.

   <details><summary>Solution 03</summary>

   ```python
   orders.loc[2,"price"]
   # Expected: 30
   ```

   </details>

4. Use position to get the last id.

   <details><summary>Solution 04</summary>

   ```python
   orders.iloc[-1,0]
   # Expected: 5
   ```

   </details>

5. First two quantities.

   <details><summary>Solution 05</summary>

   ```python
   orders.qty.head(2).tolist()
   # Expected: [2,1]
   ```

   </details>

6. Distinct cities in first-seen order.

   <details><summary>Solution 06</summary>

   ```python
   orders.city.unique().tolist()
   # Expected: ["A","B","C"]
   ```

   </details>

7. IDs for city A.

   <details><summary>Solution 07</summary>

   ```python
   orders.loc[orders.city.eq("A"),"id"].tolist()
   # Expected: [1,3]
   ```

   </details>

8. Count orders with quantity above two.

   <details><summary>Solution 08</summary>

   ```python
   orders.query("qty > 2").shape[0]
   # Expected: 2
   ```

   </details>

9. IDs with a known price and multiple units.

   <details><summary>Solution 09</summary>

   ```python
   orders.loc[orders.price.notna() & orders.qty.gt(1),"id"].tolist()
   # Expected: [1,3,5]
   ```

   </details>

10. ID of the largest order by quantity.

   <details><summary>Solution 10</summary>

   ```python
   orders.nlargest(1,"qty").id.item()
   # Expected: 5
   ```

   </details>

## Missing data and transformation

11. Count missing prices.

   <details><summary>Solution 11</summary>

   ```python
   orders.price.isna().sum()
   # Expected: 1
   ```

   </details>

12. IDs after dropping incomplete records.

   <details><summary>Solution 12</summary>

   ```python
   orders.dropna().id.tolist()
   # Expected: [1,2,3,5]
   ```

   </details>

13. Impute prices with the price median.

   <details><summary>Solution 13</summary>

   ```python
   orders.price.fillna(orders.price.median()).tolist()
   # Expected: [10,20,30,17.5,15]
   ```

   </details>

14. Forward fill the missing price.

   <details><summary>Solution 14</summary>

   ```python
   orders.price.ffill().iloc[3]
   # Expected: 30
   ```

   </details>

15. Backfill the missing price.

   <details><summary>Solution 15</summary>

   ```python
   orders.price.bfill().iloc[3]
   # Expected: 15
   ```

   </details>

16. Interpolate the missing price.

   <details><summary>Solution 16</summary>

   ```python
   orders.price.interpolate().iloc[3]
   # Expected: 22.5
   ```

   </details>

17. Compute known revenue ignoring missing values.

   <details><summary>Solution 17</summary>

   ```python
   (orders.price*orders.qty).sum()
   # Expected: 190
   ```

   </details>

18. Mean of known prices.

   <details><summary>Solution 18</summary>

   ```python
   orders.price.mean()
   # Expected: 18.75
   ```

   </details>

19. Convert invalid numeric text to null and count it.

   <details><summary>Solution 19</summary>

   ```python
   pd.to_numeric(pd.Series(["3","x"]),errors="coerce").isna().sum()
   # Expected: 1
   ```

   </details>

20. Create lowercase city labels.

   <details><summary>Solution 20</summary>

   ```python
   orders.city.str.lower().tolist()
   # Expected: ["a","b","a","c","b"]
   ```

   </details>

## Grouped summaries and pivoting

21. Sum units per city in alphabetical order.

   <details><summary>Solution 21</summary>

   ```python
   orders.groupby("city").qty.sum().tolist()
   # Expected: [5,5,2]
   ```

   </details>

22. Mean known price for A.

   <details><summary>Solution 22</summary>

   ```python
   orders.groupby("city").price.mean().loc["A"]
   # Expected: 20
   ```

   </details>

23. Count rows per city including incomplete records.

   <details><summary>Solution 23</summary>

   ```python
   orders.groupby("city").size().tolist()
   # Expected: [2,2,1]
   ```

   </details>

24. Count known prices by city.

   <details><summary>Solution 24</summary>

   ```python
   orders.groupby("city").price.count().tolist()
   # Expected: [2,2,0]
   ```

   </details>

25. Minimum and maximum units in B with agg.

   <details><summary>Solution 25</summary>

   ```python
   orders.groupby("city").qty.agg(["min","max"]).loc["B"].tolist()
   # Expected: [1,4]
   ```

   </details>

26. Broadcast city totals to orders.

   <details><summary>Solution 26</summary>

   ```python
   orders.groupby("city").qty.transform("sum").tolist()
   # Expected: [5,5,5,2,5]
   ```

   </details>

27. Running units by city in input order.

   <details><summary>Solution 27</summary>

   ```python
   orders.groupby("city").qty.cumsum().tolist()
   # Expected: [2,1,5,2,5]
   ```

   </details>

28. Dense quantity rank within cities.

   <details><summary>Solution 28</summary>

   ```python
   orders.groupby("city").qty.rank(method="dense").tolist()
   # Expected: [1,1,2,1,2]
   ```

   </details>

29. Pivot total units by city.

   <details><summary>Solution 29</summary>

   ```python
   orders.pivot_table(index="city",values="qty",aggfunc="sum").qty.tolist()
   # Expected: [5,5,2]
   ```

   </details>

30. Cross-tabulate cities against quantities above two and select true.

   <details><summary>Solution 30</summary>

   ```python
   pd.crosstab(orders.city,orders.qty.gt(2))[True].tolist()
   # Expected: [1,1,0]
   ```

   </details>

## Joins and reshaping

31. Left merge cities with regions and count unknown regions.

   <details><summary>Solution 31</summary>

   ```python
   orders.merge(regions,on="city",how="left",validate="many_to_one").region.isna().sum()
   # Expected: 1
   ```

   </details>

32. IDs that survive an inner merge.

   <details><summary>Solution 32</summary>

   ```python
   sorted(orders.merge(regions,on="city").id.tolist())
   # Expected: [1,2,3,5]
   ```

   </details>

33. Cities represented by an outer merge.

   <details><summary>Solution 33</summary>

   ```python
   sorted(orders.merge(regions,how="outer",on="city").city.unique())
   # Expected: ["A","B","C","D"]
   ```

   </details>

34. Join by indexed region key and read the second region.

   <details><summary>Solution 34</summary>

   ```python
   orders.join(regions.set_index("city"),on="city").region.iloc[1]
   # Expected: "south"
   ```

   </details>

35. Find unmatched cities using the merge indicator.

   <details><summary>Solution 35</summary>

   ```python
   orders.merge(regions,how="left",indicator=True).query('_merge == "left_only"').city.tolist()
   # Expected: ["C"]
   ```

   </details>

36. Append the first row and count duplicate rows.

   <details><summary>Solution 36</summary>

   ```python
   pd.concat([orders,orders.head(1)]).duplicated().sum()
   # Expected: 1
   ```

   </details>

37. Concatenate id and qty columns side by side.

   <details><summary>Solution 37</summary>

   ```python
   pd.concat([orders.id,orders.qty],axis=1).shape
   # Expected: (5,2)
   ```

   </details>

38. Keep the last order per city.

   <details><summary>Solution 38</summary>

   ```python
   orders.drop_duplicates("city",keep="last").id.tolist()
   # Expected: [3,4,5]
   ```

   </details>

39. Melt price and quantity to long form with id.

   <details><summary>Solution 39</summary>

   ```python
   orders.melt(id_vars="id",value_vars=["price","qty"]).shape
   # Expected: (10,3)
   ```

   </details>

40. Count distinct IDs using a city and ID index.

   <details><summary>Solution 40</summary>

   ```python
   orders.set_index(["city","id"]).index.get_level_values("id").nunique()
   # Expected: 5
   ```

   </details>

## Calendar operations on daily.csv

41. Count observed dates.

   <details><summary>Solution 41</summary>

   ```python
   daily.date.nunique()
   # Expected: 1670
   ```

   </details>

42. Earliest date as ISO text.

   <details><summary>Solution 42</summary>

   ```python
   daily.date.min().date().isoformat()
   # Expected: "2021-12-01"
   ```

   </details>

43. Last date as ISO text.

   <details><summary>Solution 43</summary>

   ```python
   daily.date.max().date().isoformat()
   # Expected: "2026-06-30"
   ```

   </details>

44. Count distinct calendar months.

   <details><summary>Solution 44</summary>

   ```python
   daily.date.dt.to_period("M").nunique()
   # Expected: 55
   ```

   </details>

45. Sum incidents by year.

   <details><summary>Solution 45</summary>

   ```python
   daily.groupby(daily.date.dt.year).incidents.sum().tolist()
   # Expected: [544,6294,6366,4773,4093,1706]
   ```

   </details>

46. Get Friday mean rounded to two decimals.

   <details><summary>Solution 46</summary>

   ```python
   round(daily.groupby(daily.date.dt.day_of_week).incidents.mean().loc[4],2)
   # Expected: 17.78
   ```

   </details>

47. Find the busiest date.

   <details><summary>Solution 47</summary>

   ```python
   daily.loc[daily.incidents.idxmax(),"date"].date().isoformat()
   # Expected: "2022-04-29"
   ```

   </details>

48. Monthly sum for April 2022 using resample.

   <details><summary>Solution 48</summary>

   ```python
   daily.set_index("date").incidents.resample("MS").sum().loc["2022-04-01"]
   # Expected: 606
   ```

   </details>

49. Count unavailable values after a seven-observation trailing average.

   <details><summary>Solution 49</summary>

   ```python
   daily.incidents.rolling(7).mean().isna().sum()
   # Expected: 6
   ```

   </details>

50. Maximum reports in a year-month cell after grouping by year and month with sum.

   <details><summary>Solution 50</summary>

   ```python
   daily.pivot_table(index=daily.date.dt.year,columns=daily.date.dt.month,values="incidents",aggfunc="sum").max().max()
   # Expected: 628
   ```

   </details>

## Data quality and interpretation

51. Number of dates lacking a delay median.

   <details><summary>Solution 51</summary>

   ```python
   daily.median_delay.isna().sum()
   # Expected: 18
   ```

   </details>

52. Check missing median exactly matches zero recordings.

   <details><summary>Solution 52</summary>

   ```python
   daily.median_delay.isna().equals(daily.recorded.eq(0))
   # Expected: True
   ```

   </details>

53. Find total unrecorded intervention times.

   <details><summary>Solution 53</summary>

   ```python
   (daily.incidents-daily.recorded).sum()
   # Expected: 6013
   ```

   </details>

54. Number of recorded intervention times.

   <details><summary>Solution 54</summary>

   ```python
   daily.recorded.sum()
   # Expected: 17763
   ```

   </details>

55. Total events in the two-hour peak.

   <details><summary>Solution 55</summary>

   ```python
   daily.peak.sum()
   # Expected: 5028
   ```

   </details>

56. Total breakdowns and property damage events.

   <details><summary>Solution 56</summary>

   ```python
   daily[["breakdown","damage"]].sum().tolist()
   # Expected: [8434,11023]
   ```

   </details>

57. Median of the available daily medians.

   <details><summary>Solution 57</summary>

   ```python
   daily.median_delay.median()
   # Expected: 18.5
   ```

   </details>

58. Most frequent daily count.

   <details><summary>Solution 58</summary>

   ```python
   daily.incidents.mode().item()
   # Expected: 15
   ```

   </details>

59. Correlation of counts and recorded times to two decimals.

   <details><summary>Solution 59</summary>

   ```python
   round(daily.incidents.corr(daily.recorded),2)
   # Expected: 0.92
   ```

   </details>

60. Check date ordering and uniqueness.

   <details><summary>Solution 60</summary>

   ```python
   daily.date.is_monotonic_increasing and daily.date.is_unique
   # Expected: True
   ```

   </details>
