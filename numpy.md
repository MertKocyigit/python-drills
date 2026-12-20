# NumPy worksheet

Use the variables in [fixtures.py](fixtures.py). Run a single solution with `python -m pytest test_numpy.py -k task_01`. Each answer includes a reference value.

## Array construction and indexing

1. Integers 0 through 5.

   <details><summary>Solution 01</summary>

   ```python
   np.arange(6)
   # Expected: [0,1,2,3,4,5]
   ```

   </details>

2. Five equally spaced points on [0,1].

   <details><summary>Solution 02</summary>

   ```python
   np.linspace(0,1,5)
   # Expected: [0,.25,.5,.75,1]
   ```

   </details>

3. Create the 2 by 2 identity matrix.

   <details><summary>Solution 03</summary>

   ```python
   np.eye(2)
   # Expected: [[1,0],[0,1]]
   ```

   </details>

4. Build a length-three vector of sevens.

   <details><summary>Solution 04</summary>

   ```python
   np.full(3,7)
   # Expected: [7,7,7]
   ```

   </details>

5. Return the dimensions of a.

   <details><summary>Solution 05</summary>

   ```python
   a.shape
   # Expected: [3,4]
   ```

   </details>

6. Count elements in a.

   <details><summary>Solution 06</summary>

   ```python
   a.size
   # Expected: 12
   ```

   </details>

7. Get the last row.

   <details><summary>Solution 07</summary>

   ```python
   a[-1]
   # Expected: [9,10,11,12]
   ```

   </details>

8. Extract the second column.

   <details><summary>Solution 08</summary>

   ```python
   a[:,1]
   # Expected: [2,6,10]
   ```

   </details>

9. Select the final two columns of rows 1 and 2 (one-based).

   <details><summary>Solution 09</summary>

   ```python
   a[:2,-2:]
   # Expected: [[3,4],[7,8]]
   ```

   </details>

10. Read the upper right and lower left corners.

   <details><summary>Solution 10</summary>

   ```python
   a[[0,2],[3,0]]
   # Expected: [4,9]
   ```

   </details>

## Shapes and axes

11. Reshape a into two rows in C order.

   <details><summary>Solution 11</summary>

   ```python
   a.reshape(2,-1)
   # Expected: [[1,2,3,4,5,6],[7,8,9,10,11,12]]
   ```

   </details>

12. Transpose a.

   <details><summary>Solution 12</summary>

   ```python
   a.T
   # Expected: [[1,5,9],[2,6,10],[3,7,11],[4,8,12]]
   ```

   </details>

13. Read a in column-major order.

   <details><summary>Solution 13</summary>

   ```python
   a.ravel(order="F")
   # Expected: [1,5,9,2,6,10,3,7,11,4,8,12]
   ```

   </details>

14. Sum each row.

   <details><summary>Solution 14</summary>

   ```python
   a.sum(axis=1)
   # Expected: [10,26,42]
   ```

   </details>

15. Sum each column.

   <details><summary>Solution 15</summary>

   ```python
   a.sum(axis=0)
   # Expected: [15,18,21,24]
   ```

   </details>

16. Keep column means as a two-dimensional row.

   <details><summary>Solution 16</summary>

   ```python
   a.mean(axis=0,keepdims=True)
   # Expected: [[5,6,7,8]]
   ```

   </details>

17. Find each column maximum.

   <details><summary>Solution 17</summary>

   ```python
   a.max(axis=0)
   # Expected: [9,10,11,12]
   ```

   </details>

18. Reverse the first row.

   <details><summary>Solution 18</summary>

   ```python
   a[0,::-1]
   # Expected: [4,3,2,1]
   ```

   </details>

19. Stack v and its negative vertically.

   <details><summary>Solution 19</summary>

   ```python
   np.vstack([v,-v])
   # Expected: [[1,2,3],[-1,-2,-3]]
   ```

   </details>

20. Turn v into a column vector.

   <details><summary>Solution 20</summary>

   ```python
   v[:,None]
   # Expected: [[1],[2],[3]]
   ```

   </details>

## Broadcasting and selection

21. Scale row i by the corresponding entry of v.

   <details><summary>Solution 21</summary>

   ```python
   a*v[:,None]
   # Expected: [[1,2,3,4],[10,12,14,16],[27,30,33,36]]
   ```

   </details>

22. Center the first row by the column means.

   <details><summary>Solution 22</summary>

   ```python
   a[0]-a.mean(axis=0)
   # Expected: [-4,-4,-4,-4]
   ```

   </details>

23. Add v to each row of a three-column identity.

   <details><summary>Solution 23</summary>

   ```python
   np.eye(3)+v
   # Expected: [[2,2,3],[1,3,3],[1,2,4]]
   ```

   </details>

24. Compute all pairwise absolute distances in v.

   <details><summary>Solution 24</summary>

   ```python
   np.abs(v[:,None]-v)
   # Expected: [[0,1,2],[1,0,1],[2,1,0]]
   ```

   </details>

25. Find entries divisible by three.

   <details><summary>Solution 25</summary>

   ```python
   a[a%3==0]
   # Expected: [3,6,9,12]
   ```

   </details>

26. Count entries strictly above eight.

   <details><summary>Solution 26</summary>

   ```python
   np.count_nonzero(a>8)
   # Expected: 4
   ```

   </details>

27. Clip v to [1.5,2.5].

   <details><summary>Solution 27</summary>

   ```python
   np.clip(v,1.5,2.5)
   # Expected: [1.5,2,2.5]
   ```

   </details>

28. Replace even entries of v by zero.

   <details><summary>Solution 28</summary>

   ```python
   np.where(v%2==0,0,v)
   # Expected: [1,0,3]
   ```

   </details>

29. Find zero-based row indices containing 6 or 11.

   <details><summary>Solution 29</summary>

   ```python
   np.flatnonzero(np.isin(a,[6,11]).any(axis=1))
   # Expected: [1,2]
   ```

   </details>

30. Return rows where all entries exceed 5.

   <details><summary>Solution 30</summary>

   ```python
   a[(a>5).all(axis=1)]
   # Expected: [[9,10,11,12]]
   ```

   </details>

## Statistics and ordering

31. Median of a.

   <details><summary>Solution 31</summary>

   ```python
   np.median(a)
   # Expected: 6.5
   ```

   </details>

32. First and third quartiles of v.

   <details><summary>Solution 32</summary>

   ```python
   np.percentile(v,[25,75])
   # Expected: [1.5,2.5]
   ```

   </details>

33. Sample standard deviation of v.

   <details><summary>Solution 33</summary>

   ```python
   v.std(ddof=1)
   # Expected: 1
   ```

   </details>

34. Population variance of v.

   <details><summary>Solution 34</summary>

   ```python
   np.var(v)
   # Expected: 2/3
   ```

   </details>

35. Weighted average with double weight on the last item.

   <details><summary>Solution 35</summary>

   ```python
   np.average(v,weights=[1,1,2])
   # Expected: 2.25
   ```

   </details>

36. Compute cumulative sums.

   <details><summary>Solution 36</summary>

   ```python
   np.cumsum(v)
   # Expected: [1,3,6]
   ```

   </details>

37. Difference consecutive squares of v.

   <details><summary>Solution 37</summary>

   ```python
   np.diff(v**2)
   # Expected: [3,5]
   ```

   </details>

38. Sort each column descending and return the first column.

   <details><summary>Solution 38</summary>

   ```python
   np.sort(a,axis=0)[::-1,0]
   # Expected: [9,5,1]
   ```

   </details>

39. Find the permutation sorting [30,10,20].

   <details><summary>Solution 39</summary>

   ```python
   np.argsort([30,10,20])
   # Expected: [1,2,0]
   ```

   </details>

40. Count occurrences for nonnegative labels 2,1,2,0,2.

   <details><summary>Solution 40</summary>

   ```python
   np.bincount([2,1,2,0,2])
   # Expected: [1,1,3]
   ```

   </details>

## Numerical methods

41. Mean of z ignoring missing values.

   <details><summary>Solution 41</summary>

   ```python
   np.nanmean(z)
   # Expected: 2
   ```

   </details>

42. Indices of missing values in z.

   <details><summary>Solution 42</summary>

   ```python
   np.flatnonzero(np.isnan(z))
   # Expected: [1]
   ```

   </details>

43. Impute the median in z.

   <details><summary>Solution 43</summary>

   ```python
   np.nan_to_num(z,nan=np.nanmedian(z))
   # Expected: [1,2,3]
   ```

   </details>

44. Dot product of v and its reversal.

   <details><summary>Solution 44</summary>

   ```python
   v @ v[::-1]
   # Expected: 10
   ```

   </details>

45. Outer product of v with itself.

   <details><summary>Solution 45</summary>

   ```python
   np.outer(v,v)
   # Expected: [[1,2,3],[2,4,6],[3,6,9]]
   ```

   </details>

46. Multiply the transpose of a by v.

   <details><summary>Solution 46</summary>

   ```python
   a.T @ v
   # Expected: [38,44,50,56]
   ```

   </details>

47. Euclidean length of v.

   <details><summary>Solution 47</summary>

   ```python
   np.linalg.norm(v)
   # Expected: np.sqrt(14)
   ```

   </details>

48. Solve 2x+y=3 and x+y=2.

   <details><summary>Solution 48</summary>

   ```python
   np.linalg.solve([[2,1],[1,1]],[3,2])
   # Expected: [1,1]
   ```

   </details>

49. Rank of a.

   <details><summary>Solution 49</summary>

   ```python
   np.linalg.matrix_rank(a)
   # Expected: 2
   ```

   </details>

50. Eigenvalues of a symmetric matrix with diagonal 3 and off-diagonal 1.

   <details><summary>Solution 50</summary>

   ```python
   np.linalg.eigvalsh([[3,1],[1,3]])
   # Expected: [2,4]
   ```

   </details>

## Vectorized analysis

51. Compute adjacent two-item moving means of v.

   <details><summary>Solution 51</summary>

   ```python
   np.convolve(v,[.5,.5],mode="valid")
   # Expected: [1.5,2.5]
   ```

   </details>

52. Scale v to the unit interval.

   <details><summary>Solution 52</summary>

   ```python
   (v-v.min())/np.ptp(v)
   # Expected: [0,.5,1]
   ```

   </details>

53. Construct a one-hot matrix for labels [1,0,1].

   <details><summary>Solution 53</summary>

   ```python
   np.eye(2)[[1,0,1]]
   # Expected: [[0,1],[1,0],[0,1]]
   ```

   </details>

54. Repeat each element in v twice.

   <details><summary>Solution 54</summary>

   ```python
   np.repeat(v,2)
   # Expected: [1,1,2,2,3,3]
   ```

   </details>

55. Tile v twice.

   <details><summary>Solution 55</summary>

   ```python
   np.tile(v,2)
   # Expected: [1,2,3,1,2,3]
   ```

   </details>

56. Use histogram bins [1,5), [5,9), [9,13].

   <details><summary>Solution 56</summary>

   ```python
   np.histogram(a,bins=[1,5,9,13])[0]
   # Expected: [4,4,4]
   ```

   </details>

57. Count observed days with at least 20 incidents.

   <details><summary>Solution 57</summary>

   ```python
   np.count_nonzero(counts>=20)
   # Expected: 399
   ```

   </details>

58. Find the day index of the highest volume.

   <details><summary>Solution 58</summary>

   ```python
   np.argmax(counts)
   # Expected: 149
   ```

   </details>

59. Median of daily counts.

   <details><summary>Solution 59</summary>

   ```python
   np.median(counts)
   # Expected: 14
   ```

   </details>

60. Total incident reports across days.

   <details><summary>Solution 60</summary>

   ```python
   np.sum(counts)
   # Expected: 23776
   ```

   </details>
