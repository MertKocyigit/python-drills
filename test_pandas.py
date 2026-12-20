"""Executable solutions. Use the worksheet to attempt each exercise first."""
from fixtures import daily, orders, pd, regions

## Tables and indexing


def test_task_01():
    """Return orders dimensions."""
    result = orders.shape
    assert result == (5,4)


def test_task_02():
    """Names of the first two columns."""
    result = orders.columns[:2].tolist()
    assert result == ["id","city"]


def test_task_03():
    """Get the price at index 2."""
    result = orders.loc[2,"price"]
    assert result == 30


def test_task_04():
    """Use position to get the last id."""
    result = orders.iloc[-1,0]
    assert result == 5


def test_task_05():
    """First two quantities."""
    result = orders.qty.head(2).tolist()
    assert result == [2,1]


def test_task_06():
    """Distinct cities in first-seen order."""
    result = orders.city.unique().tolist()
    assert result == ["A","B","C"]


def test_task_07():
    """IDs for city A."""
    result = orders.loc[orders.city.eq("A"),"id"].tolist()
    assert result == [1,3]


def test_task_08():
    """Count orders with quantity above two."""
    result = orders.query("qty > 2").shape[0]
    assert result == 2


def test_task_09():
    """IDs with a known price and multiple units."""
    result = orders.loc[orders.price.notna() & orders.qty.gt(1),"id"].tolist()
    assert result == [1,3,5]


def test_task_10():
    """ID of the largest order by quantity."""
    result = orders.nlargest(1,"qty").id.item()
    assert result == 5

## Missing data and transformation


def test_task_11():
    """Count missing prices."""
    result = orders.price.isna().sum()
    assert result == 1


def test_task_12():
    """IDs after dropping incomplete records."""
    result = orders.dropna().id.tolist()
    assert result == [1,2,3,5]


def test_task_13():
    """Impute prices with the price median."""
    result = orders.price.fillna(orders.price.median()).tolist()
    assert result == [10,20,30,17.5,15]


def test_task_14():
    """Forward fill the missing price."""
    result = orders.price.ffill().iloc[3]
    assert result == 30


def test_task_15():
    """Backfill the missing price."""
    result = orders.price.bfill().iloc[3]
    assert result == 15


def test_task_16():
    """Interpolate the missing price."""
    result = orders.price.interpolate().iloc[3]
    assert result == 22.5


def test_task_17():
    """Compute known revenue ignoring missing values."""
    result = (orders.price*orders.qty).sum()
    assert result == 190


def test_task_18():
    """Mean of known prices."""
    result = orders.price.mean()
    assert result == 18.75


def test_task_19():
    """Convert invalid numeric text to null and count it."""
    result = pd.to_numeric(pd.Series(["3","x"]),errors="coerce").isna().sum()
    assert result == 1


def test_task_20():
    """Create lowercase city labels."""
    result = orders.city.str.lower().tolist()
    assert result == ["a","b","a","c","b"]

## Grouped summaries and pivoting


def test_task_21():
    """Sum units per city in alphabetical order."""
    result = orders.groupby("city").qty.sum().tolist()
    assert result == [5,5,2]


def test_task_22():
    """Mean known price for A."""
    result = orders.groupby("city").price.mean().loc["A"]
    assert result == 20


def test_task_23():
    """Count rows per city including incomplete records."""
    result = orders.groupby("city").size().tolist()
    assert result == [2,2,1]


def test_task_24():
    """Count known prices by city."""
    result = orders.groupby("city").price.count().tolist()
    assert result == [2,2,0]


def test_task_25():
    """Minimum and maximum units in B with agg."""
    result = orders.groupby("city").qty.agg(["min","max"]).loc["B"].tolist()
    assert result == [1,4]


def test_task_26():
    """Broadcast city totals to orders."""
    result = orders.groupby("city").qty.transform("sum").tolist()
    assert result == [5,5,5,2,5]


def test_task_27():
    """Running units by city in input order."""
    result = orders.groupby("city").qty.cumsum().tolist()
    assert result == [2,1,5,2,5]


def test_task_28():
    """Dense quantity rank within cities."""
    result = orders.groupby("city").qty.rank(method="dense").tolist()
    assert result == [1,1,2,1,2]


def test_task_29():
    """Pivot total units by city."""
    result = orders.pivot_table(index="city",values="qty",aggfunc="sum").qty.tolist()
    assert result == [5,5,2]


def test_task_30():
    """Cross-tabulate cities against quantities above two and select true."""
    result = pd.crosstab(orders.city,orders.qty.gt(2))[True].tolist()
    assert result == [1,1,0]

## Joins and reshaping


def test_task_31():
    """Left merge cities with regions and count unknown regions."""
    result = orders.merge(regions,on="city",how="left",validate="many_to_one").region.isna().sum()
    assert result == 1


def test_task_32():
    """IDs that survive an inner merge."""
    result = sorted(orders.merge(regions,on="city").id.tolist())
    assert result == [1,2,3,5]


def test_task_33():
    """Cities represented by an outer merge."""
    result = sorted(orders.merge(regions,how="outer",on="city").city.unique())
    assert result == ["A","B","C","D"]


def test_task_34():
    """Join by indexed region key and read the second region."""
    result = orders.join(regions.set_index("city"),on="city").region.iloc[1]
    assert result == "south"


def test_task_35():
    """Find unmatched cities using the merge indicator."""
    result = orders.merge(regions,how="left",indicator=True).query('_merge == "left_only"').city.tolist()
    assert result == ["C"]


def test_task_36():
    """Append the first row and count duplicate rows."""
    result = pd.concat([orders,orders.head(1)]).duplicated().sum()
    assert result == 1


def test_task_37():
    """Concatenate id and qty columns side by side."""
    result = pd.concat([orders.id,orders.qty],axis=1).shape
    assert result == (5,2)


def test_task_38():
    """Keep the last order per city."""
    result = orders.drop_duplicates("city",keep="last").id.tolist()
    assert result == [3,4,5]


def test_task_39():
    """Melt price and quantity to long form with id."""
    result = orders.melt(id_vars="id",value_vars=["price","qty"]).shape
    assert result == (10,3)


def test_task_40():
    """Count distinct IDs using a city and ID index."""
    result = orders.set_index(["city","id"]).index.get_level_values("id").nunique()
    assert result == 5

## Calendar operations on daily.csv


def test_task_41():
    """Count observed dates."""
    result = daily.date.nunique()
    assert result == 1670


def test_task_42():
    """Earliest date as ISO text."""
    result = daily.date.min().date().isoformat()
    assert result == "2021-12-01"


def test_task_43():
    """Last date as ISO text."""
    result = daily.date.max().date().isoformat()
    assert result == "2026-06-30"


def test_task_44():
    """Count distinct calendar months."""
    result = daily.date.dt.to_period("M").nunique()
    assert result == 55


def test_task_45():
    """Sum incidents by year."""
    result = daily.groupby(daily.date.dt.year).incidents.sum().tolist()
    assert result == [544,6294,6366,4773,4093,1706]


def test_task_46():
    """Get Friday mean rounded to two decimals."""
    result = round(daily.groupby(daily.date.dt.day_of_week).incidents.mean().loc[4],2)
    assert result == 17.78


def test_task_47():
    """Find the busiest date."""
    result = daily.loc[daily.incidents.idxmax(),"date"].date().isoformat()
    assert result == "2022-04-29"


def test_task_48():
    """Monthly sum for April 2022 using resample."""
    result = daily.set_index("date").incidents.resample("MS").sum().loc["2022-04-01"]
    assert result == 606


def test_task_49():
    """Count unavailable values after a seven-observation trailing average."""
    result = daily.incidents.rolling(7).mean().isna().sum()
    assert result == 6


def test_task_50():
    """Maximum reports in a year-month cell after grouping by year and month with sum."""
    result = daily.pivot_table(index=daily.date.dt.year,columns=daily.date.dt.month,values="incidents",aggfunc="sum").max().max()
    assert result == 628

## Data quality and interpretation


def test_task_51():
    """Number of dates lacking a delay median."""
    result = daily.median_delay.isna().sum()
    assert result == 18


def test_task_52():
    """Check missing median exactly matches zero recordings."""
    result = daily.median_delay.isna().equals(daily.recorded.eq(0))
    assert result == True


def test_task_53():
    """Find total unrecorded intervention times."""
    result = (daily.incidents-daily.recorded).sum()
    assert result == 6013


def test_task_54():
    """Number of recorded intervention times."""
    result = daily.recorded.sum()
    assert result == 17763


def test_task_55():
    """Total events in the two-hour peak."""
    result = daily.peak.sum()
    assert result == 5028


def test_task_56():
    """Total breakdowns and property damage events."""
    result = daily[["breakdown","damage"]].sum().tolist()
    assert result == [8434,11023]


def test_task_57():
    """Median of the available daily medians."""
    result = daily.median_delay.median()
    assert result == 18.5


def test_task_58():
    """Most frequent daily count."""
    result = daily.incidents.mode().item()
    assert result == 15


def test_task_59():
    """Correlation of counts and recorded times to two decimals."""
    result = round(daily.incidents.corr(daily.recorded),2)
    assert result == 0.92


def test_task_60():
    """Check date ordering and uniqueness."""
    result = daily.date.is_monotonic_increasing and daily.date.is_unique
    assert result == True
