from performance import run_analysis

def dummy_function(num: int) -> int:
    for i in range(num):
        pass

run_analysis([100, 200, 400], dummy_function)