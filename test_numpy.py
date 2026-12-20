"""Executable solutions. Use the worksheet to attempt each exercise first."""
from fixtures import a, counts, np, v, z

## Array construction and indexing


def test_task_01():
    """Integers 0 through 5."""
    result = np.arange(6)
    np.testing.assert_allclose(result, [0,1,2,3,4,5])


def test_task_02():
    """Five equally spaced points on [0,1]."""
    result = np.linspace(0,1,5)
    np.testing.assert_allclose(result, [0,.25,.5,.75,1])


def test_task_03():
    """Create the 2 by 2 identity matrix."""
    result = np.eye(2)
    np.testing.assert_allclose(result, [[1,0],[0,1]])


def test_task_04():
    """Build a length-three vector of sevens."""
    result = np.full(3,7)
    np.testing.assert_allclose(result, [7,7,7])


def test_task_05():
    """Return the dimensions of a."""
    result = a.shape
    np.testing.assert_allclose(result, [3,4])


def test_task_06():
    """Count elements in a."""
    result = a.size
    np.testing.assert_allclose(result, 12)


def test_task_07():
    """Get the last row."""
    result = a[-1]
    np.testing.assert_allclose(result, [9,10,11,12])


def test_task_08():
    """Extract the second column."""
    result = a[:,1]
    np.testing.assert_allclose(result, [2,6,10])


def test_task_09():
    """Select the final two columns of rows 1 and 2 (one-based)."""
    result = a[:2,-2:]
    np.testing.assert_allclose(result, [[3,4],[7,8]])


def test_task_10():
    """Read the upper right and lower left corners."""
    result = a[[0,2],[3,0]]
    np.testing.assert_allclose(result, [4,9])

## Shapes and axes


def test_task_11():
    """Reshape a into two rows in C order."""
    result = a.reshape(2,-1)
    np.testing.assert_allclose(result, [[1,2,3,4,5,6],[7,8,9,10,11,12]])


def test_task_12():
    """Transpose a."""
    result = a.T
    np.testing.assert_allclose(result, [[1,5,9],[2,6,10],[3,7,11],[4,8,12]])


def test_task_13():
    """Read a in column-major order."""
    result = a.ravel(order="F")
    np.testing.assert_allclose(result, [1,5,9,2,6,10,3,7,11,4,8,12])


def test_task_14():
    """Sum each row."""
    result = a.sum(axis=1)
    np.testing.assert_allclose(result, [10,26,42])


def test_task_15():
    """Sum each column."""
    result = a.sum(axis=0)
    np.testing.assert_allclose(result, [15,18,21,24])


def test_task_16():
    """Keep column means as a two-dimensional row."""
    result = a.mean(axis=0,keepdims=True)
    np.testing.assert_allclose(result, [[5,6,7,8]])


def test_task_17():
    """Find each column maximum."""
    result = a.max(axis=0)
    np.testing.assert_allclose(result, [9,10,11,12])


def test_task_18():
    """Reverse the first row."""
    result = a[0,::-1]
    np.testing.assert_allclose(result, [4,3,2,1])


def test_task_19():
    """Stack v and its negative vertically."""
    result = np.vstack([v,-v])
    np.testing.assert_allclose(result, [[1,2,3],[-1,-2,-3]])


def test_task_20():
    """Turn v into a column vector."""
    result = v[:,None]
    np.testing.assert_allclose(result, [[1],[2],[3]])

## Broadcasting and selection


def test_task_21():
    """Scale row i by the corresponding entry of v."""
    result = a*v[:,None]
    np.testing.assert_allclose(result, [[1,2,3,4],[10,12,14,16],[27,30,33,36]])


def test_task_22():
    """Center the first row by the column means."""
    result = a[0]-a.mean(axis=0)
    np.testing.assert_allclose(result, [-4,-4,-4,-4])


def test_task_23():
    """Add v to each row of a three-column identity."""
    result = np.eye(3)+v
    np.testing.assert_allclose(result, [[2,2,3],[1,3,3],[1,2,4]])


def test_task_24():
    """Compute all pairwise absolute distances in v."""
    result = np.abs(v[:,None]-v)
    np.testing.assert_allclose(result, [[0,1,2],[1,0,1],[2,1,0]])


def test_task_25():
    """Find entries divisible by three."""
    result = a[a%3==0]
    np.testing.assert_allclose(result, [3,6,9,12])


def test_task_26():
    """Count entries strictly above eight."""
    result = np.count_nonzero(a>8)
    np.testing.assert_allclose(result, 4)


def test_task_27():
    """Clip v to [1.5,2.5]."""
    result = np.clip(v,1.5,2.5)
    np.testing.assert_allclose(result, [1.5,2,2.5])


def test_task_28():
    """Replace even entries of v by zero."""
    result = np.where(v%2==0,0,v)
    np.testing.assert_allclose(result, [1,0,3])


def test_task_29():
    """Find zero-based row indices containing 6 or 11."""
    result = np.flatnonzero(np.isin(a,[6,11]).any(axis=1))
    np.testing.assert_allclose(result, [1,2])


def test_task_30():
    """Return rows where all entries exceed 5."""
    result = a[(a>5).all(axis=1)]
    np.testing.assert_allclose(result, [[9,10,11,12]])

## Statistics and ordering


def test_task_31():
    """Median of a."""
    result = np.median(a)
    np.testing.assert_allclose(result, 6.5)


def test_task_32():
    """First and third quartiles of v."""
    result = np.percentile(v,[25,75])
    np.testing.assert_allclose(result, [1.5,2.5])


def test_task_33():
    """Sample standard deviation of v."""
    result = v.std(ddof=1)
    np.testing.assert_allclose(result, 1)


def test_task_34():
    """Population variance of v."""
    result = np.var(v)
    np.testing.assert_allclose(result, 2/3)


def test_task_35():
    """Weighted average with double weight on the last item."""
    result = np.average(v,weights=[1,1,2])
    np.testing.assert_allclose(result, 2.25)


def test_task_36():
    """Compute cumulative sums."""
    result = np.cumsum(v)
    np.testing.assert_allclose(result, [1,3,6])


def test_task_37():
    """Difference consecutive squares of v."""
    result = np.diff(v**2)
    np.testing.assert_allclose(result, [3,5])


def test_task_38():
    """Sort each column descending and return the first column."""
    result = np.sort(a,axis=0)[::-1,0]
    np.testing.assert_allclose(result, [9,5,1])


def test_task_39():
    """Find the permutation sorting [30,10,20]."""
    result = np.argsort([30,10,20])
    np.testing.assert_allclose(result, [1,2,0])


def test_task_40():
    """Count occurrences for nonnegative labels 2,1,2,0,2."""
    result = np.bincount([2,1,2,0,2])
    np.testing.assert_allclose(result, [1,1,3])

## Numerical methods


def test_task_41():
    """Mean of z ignoring missing values."""
    result = np.nanmean(z)
    np.testing.assert_allclose(result, 2)


def test_task_42():
    """Indices of missing values in z."""
    result = np.flatnonzero(np.isnan(z))
    np.testing.assert_allclose(result, [1])


def test_task_43():
    """Impute the median in z."""
    result = np.nan_to_num(z,nan=np.nanmedian(z))
    np.testing.assert_allclose(result, [1,2,3])


def test_task_44():
    """Dot product of v and its reversal."""
    result = v @ v[::-1]
    np.testing.assert_allclose(result, 10)


def test_task_45():
    """Outer product of v with itself."""
    result = np.outer(v,v)
    np.testing.assert_allclose(result, [[1,2,3],[2,4,6],[3,6,9]])


def test_task_46():
    """Multiply the transpose of a by v."""
    result = a.T @ v
    np.testing.assert_allclose(result, [38,44,50,56])


def test_task_47():
    """Euclidean length of v."""
    result = np.linalg.norm(v)
    np.testing.assert_allclose(result, np.sqrt(14))


def test_task_48():
    """Solve 2x+y=3 and x+y=2."""
    result = np.linalg.solve([[2,1],[1,1]],[3,2])
    np.testing.assert_allclose(result, [1,1])


def test_task_49():
    """Rank of a."""
    result = np.linalg.matrix_rank(a)
    np.testing.assert_allclose(result, 2)


def test_task_50():
    """Eigenvalues of a symmetric matrix with diagonal 3 and off-diagonal 1."""
    result = np.linalg.eigvalsh([[3,1],[1,3]])
    np.testing.assert_allclose(result, [2,4])

## Vectorized analysis


def test_task_51():
    """Compute adjacent two-item moving means of v."""
    result = np.convolve(v,[.5,.5],mode="valid")
    np.testing.assert_allclose(result, [1.5,2.5])


def test_task_52():
    """Scale v to the unit interval."""
    result = (v-v.min())/np.ptp(v)
    np.testing.assert_allclose(result, [0,.5,1])


def test_task_53():
    """Construct a one-hot matrix for labels [1,0,1]."""
    result = np.eye(2)[[1,0,1]]
    np.testing.assert_allclose(result, [[0,1],[1,0],[0,1]])


def test_task_54():
    """Repeat each element in v twice."""
    result = np.repeat(v,2)
    np.testing.assert_allclose(result, [1,1,2,2,3,3])


def test_task_55():
    """Tile v twice."""
    result = np.tile(v,2)
    np.testing.assert_allclose(result, [1,2,3,1,2,3])


def test_task_56():
    """Use histogram bins [1,5), [5,9), [9,13]."""
    result = np.histogram(a,bins=[1,5,9,13])[0]
    np.testing.assert_allclose(result, [4,4,4])


def test_task_57():
    """Count observed days with at least 20 incidents."""
    result = np.count_nonzero(counts>=20)
    np.testing.assert_allclose(result, 399)


def test_task_58():
    """Find the day index of the highest volume."""
    result = np.argmax(counts)
    np.testing.assert_allclose(result, 149)


def test_task_59():
    """Median of daily counts."""
    result = np.median(counts)
    np.testing.assert_allclose(result, 14)


def test_task_60():
    """Total incident reports across days."""
    result = np.sum(counts)
    np.testing.assert_allclose(result, 23776)
