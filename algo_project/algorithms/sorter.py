import random
import time


class ComplexityMetrics:
    """Class to track algorithm complexity metrics."""
    def __init__(self):
        self.comparisons = 0
        self.swaps = 0
        self.max_recursion_depth = 0
        self.current_depth = 0
        self.start_time = None
        self.end_time = None
    
    def reset(self):
        """Reset all metrics."""
        self.comparisons = 0
        self.swaps = 0
        self.max_recursion_depth = 0
        self.current_depth = 0
        self.start_time = None
        self.end_time = None
    
    def start_timer(self):
        """Start timing."""
        self.start_time = time.time()
    
    def stop_timer(self):
        """Stop timing."""
        self.end_time = time.time()
    
    def get_execution_time(self):
        """Get execution time in milliseconds."""
        if self.start_time and self.end_time:
            return (self.end_time - self.start_time) * 1000
        return 0
    
    def increment_comparison(self):
        """Increment comparison counter."""
        self.comparisons += 1
    
    def increment_swap(self):
        """Increment swap counter."""
        self.swaps += 1
    
    def enter_recursion(self):
        """Track entering a recursive call."""
        self.current_depth += 1
        if self.current_depth > self.max_recursion_depth:
            self.max_recursion_depth = self.current_depth
    
    def exit_recursion(self):
        """Track exiting a recursive call."""
        self.current_depth -= 1
    
    def get_metrics(self, n):
        """
        Get all metrics as a dictionary.
        
        Args:
            n: Number of elements being sorted
        
        Returns:
            Dictionary with all metrics and complexity analysis
        """
        import math
        
        execution_time = self.get_execution_time()
        
        # Calculate theoretical complexities
        theoretical_best = n * math.log2(n) if n > 0 else 0
        theoretical_avg = n * math.log2(n) if n > 0 else 0
        theoretical_worst = n * n
        
        return {
            'comparisons': self.comparisons,
            'swaps': self.swaps,
            'max_recursion_depth': self.max_recursion_depth,
            'execution_time_ms': round(execution_time, 3),
            'input_size': n,
            'time_complexity': {
                'best_case': 'O(n log n)',
                'average_case': 'O(n log n)',
                'worst_case': 'O(n²)',
                'actual': f'{self.comparisons} comparisons'
            },
            'space_complexity': {
                'description': 'O(log n) average case',
                'recursion_depth': self.max_recursion_depth,
                'theoretical_avg_depth': math.ceil(math.log2(n)) if n > 0 else 0
            }
        }


# Global metrics object
metrics = ComplexityMetrics()


def randomized_partition(arr, low, high):
    """
    Partition array around a random pivot.
    Returns the final position of the pivot element.
    Tracks comparisons and swaps for complexity analysis.
    """
    # Choose random pivot and swap with last element
    pivot_index = random.randint(low, high)
    if pivot_index != high:
        arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
        metrics.increment_swap()
    
    pivot = arr[high]['speed']
    i = low - 1
    
    # Partition array
    for j in range(low, high):
        metrics.increment_comparison()
        if arr[j]['speed'] >= pivot:  # Sort in descending order (fastest first)
            i += 1
            if i != j:
                arr[i], arr[j] = arr[j], arr[i]
                metrics.increment_swap()
    
    if i + 1 != high:
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        metrics.increment_swap()
    
    return i + 1


def randomized_quicksort(arr, low=0, high=None, track_metrics=False):
    """
    Randomized QuickSort algorithm.
    Sorts racers by speed in descending order (fastest first).
    
    Args:
        arr: List of racer dictionaries with 'name' and 'speed' keys
        low: Starting index
        high: Ending index
        track_metrics: Whether to track and return complexity metrics
    
    Returns:
        If track_metrics is True: tuple of (sorted_array, metrics_dict)
        Otherwise: sorted_array
    """
    if high is None:
        high = len(arr) - 1
    
    # Initialize metrics if this is the first call
    if track_metrics and low == 0:
        metrics.reset()
        metrics.start_timer()
    
    if low < high:
        # Track recursion depth
        metrics.enter_recursion()
        
        # Partition and get pivot position
        pivot_pos = randomized_partition(arr, low, high)
        
        # Recursively sort elements before and after partition
        randomized_quicksort(arr, low, pivot_pos - 1, track_metrics=False)
        randomized_quicksort(arr, pivot_pos + 1, high, track_metrics=False)
        
        # Exit recursion
        metrics.exit_recursion()
    
    # Return metrics if requested and this is the final call
    if track_metrics and low == 0:
        metrics.stop_timer()
        return arr, metrics.get_metrics(len(arr))
    
    return arr


def randomized_select(arr, low, high, k):
    """
    Randomized selection algorithm (QuickSelect).
    Finds the k-th smallest element in expected O(n) time.
    
    Args:
        arr: List of racer dictionaries
        low: Starting index
        high: Ending index
        k: Order statistic to find (0-indexed)
    
    Returns:
        The k-th element
    """
    if low == high:
        return arr[low]
    
    # Partition around random pivot
    pivot_pos = randomized_partition(arr, low, high)
    
    # Determine which partition contains k-th element
    if k == pivot_pos:
        return arr[k]
    elif k < pivot_pos:
        return randomized_select(arr, low, pivot_pos - 1, k)
    else:
        return randomized_select(arr, pivot_pos + 1, high, k)


def find_median(racers):
    """
    Find the median racer using randomized selection algorithm.
    
    Args:
        racers: List of racer dictionaries
    
    Returns:
        The median racer dictionary
    """
    if not racers:
        return None
    
    # Create a copy to avoid modifying original
    arr_copy = racers.copy()
    n = len(arr_copy)
    
    # For median, we want the middle element
    # Using 0-indexed: median is at position n//2 for odd n, or (n-1)//2 for even n
    median_index = n // 2
    
    median_racer = randomized_select(arr_copy, 0, n - 1, median_index)
    return median_racer
