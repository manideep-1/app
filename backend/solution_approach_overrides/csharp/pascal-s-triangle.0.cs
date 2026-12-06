public class Solution {
    public List<List<int>> generate(int numRows) {
        var triangle = new List<List<int>>();
        for (int i = 0; i < numRows; i++) {
            // Every row starts and ends with 1; the inner values are sums of the two values above.
            var row = new List<int> { 1 };
            for (int j = 1; j < i; j++) {
                row.Add(triangle[i - 1][j - 1] + triangle[i - 1][j]);
            }
            if (i > 0) row.Add(1);
            triangle.Add(row);
        }
        return triangle;
    }
}
