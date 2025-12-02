# Task:
Compare algorithms merge, insert, and TimSort for timecomplexity.

# Results (using timeit lib):
Average execution time:
      - Insertion Sort: 0.083423s
      - Merge Sort:     0.001778s
      - Tim Sort:       0.001670s    

# Conclusion:
You can see that on average TimSort is the fastest among the three algorithms, followed closely by Merge Sort, while Insertion Sort is significantly slower, especially for larger arrays. However, Insertion Sort can perform well on small or nearly sorted datasets.