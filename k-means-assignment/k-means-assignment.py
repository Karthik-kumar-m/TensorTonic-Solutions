def k_means_assignment(points: list, centroids: list) -> list:
    """
    Returns the nearest-centroid index for every point.
    """
    res = []
    for point in points:
        min_dist = float('inf')
        min_idx = 0
        for idx, centroid in enumerate(centroids):
            # Works for any number of dimensions (1D, 2D, 3D, etc.)
            dist = sum((p - c) ** 2 for p, c in zip(point, centroid))
            if dist < min_dist:
                min_dist = dist
                min_idx = idx
        res.append(min_idx)
    return res
