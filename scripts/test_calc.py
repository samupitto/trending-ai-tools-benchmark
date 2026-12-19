from calc import median, clamp
def test_median_odd(): assert median([3,1,2])==2
def test_median_even(): assert median([1,2,3,4])==2.5
def test_median_single(): assert median([7])==7
def test_clamp(): assert clamp(5,0,3)==3 and clamp(-1,0,3)==0
if __name__=="__main__":
    test_median_odd(); test_median_even(); test_median_single(); test_clamp(); print("ALL PASS")
