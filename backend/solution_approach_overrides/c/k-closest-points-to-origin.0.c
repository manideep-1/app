static long long squaredDistance(const int *point) {
    return (long long) point[0] * point[0] + (long long) point[1] * point[1];
}

static int byDistance(const void *a, const void *b) {
    long long da = squaredDistance(*(int *const *) a), db = squaredDistance(*(int *const *) b);
    return (da > db) - (da < db);
}

int** kClosestPointsToOrigin(int** points, int pointsSize, int* pointsColSize, int k,
                             int* returnSize, int** returnColumnSizes) {
    if (k > pointsSize) k = pointsSize;
    if (k < 0) k = 0;
    // Sort every point by its squared distance (on a copy of the row pointers)...
    int **ordered = malloc(sizeof(int *) * (pointsSize > 0 ? pointsSize : 1));
    for (int i = 0; i < pointsSize; i++) ordered[i] = points[i];
    qsort(ordered, pointsSize, sizeof(int *), byDistance);

    // ...and take the first k.
    int **result = malloc(sizeof(int *) * (k > 0 ? k : 1));
    *returnColumnSizes = malloc(sizeof(int) * (k > 0 ? k : 1));
    for (int i = 0; i < k; i++) {
        result[i] = malloc(sizeof(int) * 2);
        result[i][0] = ordered[i][0];
        result[i][1] = ordered[i][1];
        (*returnColumnSizes)[i] = 2;
    }
    *returnSize = k;
    free(ordered);
    return result;
}
