from decode_ways import Solution

from decode_ways import *

def test_numDecodings_12():
    '''Test case for input "12" expecting output 2'''
    assert Solution().numDecodings("12") == 2

def test_numDecodings_226():
    '''Test case for input "226" expecting output 3'''
    assert Solution().numDecodings("226") == 3

def test_numDecodings_06():
    '''Test case for input "06" expecting output 0, since "06" is not valid'''
    assert Solution().numDecodings("06") == 0

def test_numDecodings_10():
    '''Test case for input "10" expecting output 1, since "10" is "J"'''
    assert Solution().numDecodings("10") == 1

def test_numDecodings_26():
    '''Test case for input "26" expecting output 1, since "26" is "Z"'''
    assert Solution().numDecodings("26") == 0

def test_numDecodings_100():
    '''Test case for input "100" expecting output 1, since "100" is "CD"'''
    assert Solution().numDecodings("100") == 0

def test_numDecodings_11106():
    '''Test case for input "11106" expecting output 2, since it can be decoded as "AAJF" or "KJF"'''
    assert Solution().numDecodings("11106") == 2
