# Generated from c:/Users/nctru/Downloads/oplang-compiler-main/oplang-compiler-main/src/grammar/OPLang.g4 by ANTLR 4.13.1
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,70,598,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,26,
        2,27,7,27,2,28,7,28,2,29,7,29,2,30,7,30,2,31,7,31,2,32,7,32,2,33,
        7,33,2,34,7,34,2,35,7,35,2,36,7,36,2,37,7,37,2,38,7,38,2,39,7,39,
        2,40,7,40,2,41,7,41,2,42,7,42,2,43,7,43,2,44,7,44,2,45,7,45,2,46,
        7,46,2,47,7,47,2,48,7,48,2,49,7,49,2,50,7,50,2,51,7,51,2,52,7,52,
        2,53,7,53,2,54,7,54,2,55,7,55,2,56,7,56,2,57,7,57,2,58,7,58,2,59,
        7,59,2,60,7,60,2,61,7,61,2,62,7,62,2,63,7,63,2,64,7,64,1,0,4,0,132,
        8,0,11,0,12,0,133,1,0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
        1,1,1,1,1,1,1,1,1,3,1,152,8,1,1,2,1,2,1,2,1,2,3,2,158,8,2,1,3,1,
        3,3,3,162,8,3,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,
        4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,3,4,190,8,
        4,1,5,1,5,1,6,1,6,1,6,1,6,1,6,3,6,199,8,6,1,7,1,7,1,7,1,7,3,7,205,
        8,7,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,
        1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,3,8,235,8,8,
        1,9,1,9,1,9,1,9,3,9,241,8,9,1,10,1,10,1,11,1,11,3,11,247,8,11,1,
        12,1,12,1,12,1,12,1,12,3,12,254,8,12,1,13,1,13,1,13,1,13,1,13,1,
        13,1,13,3,13,263,8,13,1,14,1,14,1,14,3,14,268,8,14,1,15,1,15,1,15,
        1,15,1,15,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,17,1,17,1,17,1,17,
        1,17,1,17,1,18,1,18,1,18,1,18,1,18,1,18,1,19,1,19,1,19,1,19,1,19,
        1,19,1,19,3,19,301,8,19,1,20,1,20,1,20,1,20,1,21,1,21,1,21,1,21,
        1,21,1,21,3,21,313,8,21,1,22,1,22,1,22,1,22,3,22,319,8,22,1,23,1,
        23,1,23,1,23,1,23,1,23,1,23,1,23,1,23,3,23,330,8,23,1,24,1,24,1,
        24,1,24,1,24,3,24,337,8,24,1,25,1,25,1,25,1,25,3,25,343,8,25,1,26,
        1,26,1,26,1,26,3,26,349,8,26,1,27,1,27,1,27,1,27,1,27,1,28,1,28,
        1,28,1,28,1,28,1,28,1,28,1,28,1,28,1,28,3,28,366,8,28,1,29,1,29,
        1,29,1,29,1,29,1,30,1,30,1,30,1,30,1,30,1,30,1,30,1,30,1,30,1,30,
        1,30,1,30,1,30,3,30,386,8,30,1,31,1,31,1,31,1,31,1,31,1,31,1,31,
        1,31,1,31,1,31,1,31,1,31,1,31,1,31,1,31,1,31,1,31,1,31,3,31,406,
        8,31,1,32,1,32,1,32,1,33,1,33,1,33,1,34,1,34,1,34,1,34,1,35,1,35,
        1,35,1,35,3,35,422,8,35,1,36,1,36,1,37,1,37,1,37,1,37,1,37,1,38,
        1,38,1,39,1,39,1,40,1,40,1,40,1,41,1,41,1,41,3,41,441,8,41,1,42,
        1,42,1,43,1,43,1,43,1,44,1,44,1,44,1,44,1,44,1,44,1,44,1,44,1,44,
        3,44,457,8,44,1,45,1,45,1,45,1,46,1,46,1,46,1,46,1,46,3,46,467,8,
        46,1,47,1,47,1,47,1,47,1,47,1,47,1,47,1,47,1,47,5,47,478,8,47,10,
        47,12,47,481,9,47,1,48,1,48,1,48,1,48,1,48,1,48,1,48,1,48,1,48,5,
        48,492,8,48,10,48,12,48,495,9,48,1,49,1,49,1,49,1,49,1,49,1,49,1,
        49,1,49,1,49,1,49,1,49,1,49,1,49,1,49,1,49,5,49,512,8,49,10,49,12,
        49,515,9,49,1,50,1,50,1,50,1,50,1,50,1,50,5,50,523,8,50,10,50,12,
        50,526,9,50,1,51,1,51,1,51,3,51,531,8,51,1,52,1,52,1,52,1,52,1,52,
        3,52,538,8,52,1,53,1,53,1,53,1,54,1,54,1,54,1,54,3,54,547,8,54,1,
        55,1,55,1,55,1,55,1,56,1,56,1,56,1,57,1,57,1,57,1,57,1,57,3,57,561,
        8,57,1,58,1,58,1,58,1,58,1,58,1,58,3,58,569,8,58,1,59,1,59,1,59,
        1,59,3,59,575,8,59,1,60,1,60,1,60,1,60,1,60,1,60,1,61,1,61,1,62,
        1,62,3,62,587,8,62,1,63,1,63,1,63,1,63,1,63,3,63,594,8,63,1,64,1,
        64,1,64,0,4,94,96,98,100,65,0,2,4,6,8,10,12,14,16,18,20,22,24,26,
        28,30,32,34,36,38,40,42,44,46,48,50,52,54,56,58,60,62,64,66,68,70,
        72,74,76,78,80,82,84,86,88,90,92,94,96,98,100,102,104,106,108,110,
        112,114,116,118,120,122,124,126,128,0,6,5,0,16,16,23,23,25,25,27,
        27,40,40,6,0,16,16,23,23,25,25,27,27,33,33,40,40,5,0,16,16,23,23,
        25,25,27,27,33,33,4,0,16,16,23,23,25,25,27,27,9,0,9,11,13,13,16,
        16,23,23,25,25,27,27,33,33,35,35,40,40,2,0,9,13,40,40,601,0,131,
        1,0,0,0,2,151,1,0,0,0,4,157,1,0,0,0,6,161,1,0,0,0,8,189,1,0,0,0,
        10,191,1,0,0,0,12,198,1,0,0,0,14,204,1,0,0,0,16,234,1,0,0,0,18,240,
        1,0,0,0,20,242,1,0,0,0,22,246,1,0,0,0,24,253,1,0,0,0,26,262,1,0,
        0,0,28,267,1,0,0,0,30,269,1,0,0,0,32,274,1,0,0,0,34,281,1,0,0,0,
        36,287,1,0,0,0,38,300,1,0,0,0,40,302,1,0,0,0,42,312,1,0,0,0,44,318,
        1,0,0,0,46,329,1,0,0,0,48,336,1,0,0,0,50,342,1,0,0,0,52,348,1,0,
        0,0,54,350,1,0,0,0,56,365,1,0,0,0,58,367,1,0,0,0,60,385,1,0,0,0,
        62,405,1,0,0,0,64,407,1,0,0,0,66,410,1,0,0,0,68,413,1,0,0,0,70,421,
        1,0,0,0,72,423,1,0,0,0,74,425,1,0,0,0,76,430,1,0,0,0,78,432,1,0,
        0,0,80,434,1,0,0,0,82,440,1,0,0,0,84,442,1,0,0,0,86,444,1,0,0,0,
        88,456,1,0,0,0,90,458,1,0,0,0,92,466,1,0,0,0,94,468,1,0,0,0,96,482,
        1,0,0,0,98,496,1,0,0,0,100,516,1,0,0,0,102,530,1,0,0,0,104,537,1,
        0,0,0,106,539,1,0,0,0,108,546,1,0,0,0,110,548,1,0,0,0,112,552,1,
        0,0,0,114,560,1,0,0,0,116,568,1,0,0,0,118,574,1,0,0,0,120,576,1,
        0,0,0,122,582,1,0,0,0,124,586,1,0,0,0,126,593,1,0,0,0,128,595,1,
        0,0,0,130,132,3,2,1,0,131,130,1,0,0,0,132,133,1,0,0,0,133,131,1,
        0,0,0,133,134,1,0,0,0,134,135,1,0,0,0,135,136,5,0,0,1,136,1,1,0,
        0,0,137,138,5,18,0,0,138,139,5,40,0,0,139,140,5,22,0,0,140,141,5,
        40,0,0,141,142,5,59,0,0,142,143,3,4,2,0,143,144,5,60,0,0,144,152,
        1,0,0,0,145,146,5,18,0,0,146,147,5,40,0,0,147,148,5,59,0,0,148,149,
        3,4,2,0,149,150,5,60,0,0,150,152,1,0,0,0,151,137,1,0,0,0,151,145,
        1,0,0,0,152,3,1,0,0,0,153,154,3,6,3,0,154,155,3,4,2,0,155,158,1,
        0,0,0,156,158,1,0,0,0,157,153,1,0,0,0,157,156,1,0,0,0,158,5,1,0,
        0,0,159,162,3,8,4,0,160,162,3,16,8,0,161,159,1,0,0,0,161,160,1,0,
        0,0,162,7,1,0,0,0,163,164,5,36,0,0,164,165,5,37,0,0,165,166,3,10,
        5,0,166,167,3,12,6,0,167,168,5,63,0,0,168,190,1,0,0,0,169,170,5,
        37,0,0,170,171,5,36,0,0,171,172,3,10,5,0,172,173,3,12,6,0,173,174,
        5,63,0,0,174,190,1,0,0,0,175,176,5,36,0,0,176,177,3,10,5,0,177,178,
        3,12,6,0,178,179,5,63,0,0,179,190,1,0,0,0,180,181,5,37,0,0,181,182,
        3,10,5,0,182,183,3,12,6,0,183,184,5,63,0,0,184,190,1,0,0,0,185,186,
        3,10,5,0,186,187,3,12,6,0,187,188,5,63,0,0,188,190,1,0,0,0,189,163,
        1,0,0,0,189,169,1,0,0,0,189,175,1,0,0,0,189,180,1,0,0,0,189,185,
        1,0,0,0,190,9,1,0,0,0,191,192,7,0,0,0,192,11,1,0,0,0,193,194,3,14,
        7,0,194,195,5,66,0,0,195,196,3,12,6,0,196,199,1,0,0,0,197,199,3,
        14,7,0,198,193,1,0,0,0,198,197,1,0,0,0,199,13,1,0,0,0,200,201,5,
        40,0,0,201,202,5,1,0,0,202,205,3,84,42,0,203,205,5,40,0,0,204,200,
        1,0,0,0,204,203,1,0,0,0,205,15,1,0,0,0,206,207,5,37,0,0,207,208,
        3,18,9,0,208,209,5,40,0,0,209,210,5,61,0,0,210,211,3,22,11,0,211,
        212,5,62,0,0,212,213,3,40,20,0,213,235,1,0,0,0,214,215,5,37,0,0,
        215,216,3,18,9,0,216,217,5,40,0,0,217,218,5,61,0,0,218,219,5,62,
        0,0,219,220,3,40,20,0,220,235,1,0,0,0,221,222,3,18,9,0,222,223,5,
        40,0,0,223,224,5,61,0,0,224,225,3,22,11,0,225,226,5,62,0,0,226,227,
        3,40,20,0,227,235,1,0,0,0,228,229,3,18,9,0,229,230,5,40,0,0,230,
        231,5,61,0,0,231,232,5,62,0,0,232,233,3,40,20,0,233,235,1,0,0,0,
        234,206,1,0,0,0,234,214,1,0,0,0,234,221,1,0,0,0,234,228,1,0,0,0,
        235,17,1,0,0,0,236,237,3,20,10,0,237,238,5,68,0,0,238,241,1,0,0,
        0,239,241,3,20,10,0,240,236,1,0,0,0,240,239,1,0,0,0,241,19,1,0,0,
        0,242,243,7,1,0,0,243,21,1,0,0,0,244,247,3,24,12,0,245,247,1,0,0,
        0,246,244,1,0,0,0,246,245,1,0,0,0,247,23,1,0,0,0,248,249,3,26,13,
        0,249,250,5,63,0,0,250,251,3,24,12,0,251,254,1,0,0,0,252,254,3,26,
        13,0,253,248,1,0,0,0,253,252,1,0,0,0,254,25,1,0,0,0,255,256,3,20,
        10,0,256,257,5,68,0,0,257,258,5,70,0,0,258,263,1,0,0,0,259,260,3,
        20,10,0,260,261,5,70,0,0,261,263,1,0,0,0,262,255,1,0,0,0,262,259,
        1,0,0,0,263,27,1,0,0,0,264,268,3,30,15,0,265,268,3,32,16,0,266,268,
        3,34,17,0,267,264,1,0,0,0,267,265,1,0,0,0,267,266,1,0,0,0,268,29,
        1,0,0,0,269,270,5,40,0,0,270,271,5,61,0,0,271,272,5,62,0,0,272,273,
        3,40,20,0,273,31,1,0,0,0,274,275,5,40,0,0,275,276,5,61,0,0,276,277,
        5,40,0,0,277,278,5,2,0,0,278,279,5,62,0,0,279,280,3,40,20,0,280,
        33,1,0,0,0,281,282,5,40,0,0,282,283,5,61,0,0,283,284,3,22,11,0,284,
        285,5,62,0,0,285,286,3,40,20,0,286,35,1,0,0,0,287,288,5,67,0,0,288,
        289,5,40,0,0,289,290,5,61,0,0,290,291,5,62,0,0,291,292,3,40,20,0,
        292,37,1,0,0,0,293,301,3,40,20,0,294,301,3,54,27,0,295,301,3,60,
        30,0,296,301,3,62,31,0,297,301,3,64,32,0,298,301,3,66,33,0,299,301,
        3,68,34,0,300,293,1,0,0,0,300,294,1,0,0,0,300,295,1,0,0,0,300,296,
        1,0,0,0,300,297,1,0,0,0,300,298,1,0,0,0,300,299,1,0,0,0,301,39,1,
        0,0,0,302,303,5,59,0,0,303,304,3,42,21,0,304,305,5,60,0,0,305,41,
        1,0,0,0,306,307,3,44,22,0,307,308,3,52,26,0,308,313,1,0,0,0,309,
        313,3,44,22,0,310,313,3,52,26,0,311,313,1,0,0,0,312,306,1,0,0,0,
        312,309,1,0,0,0,312,310,1,0,0,0,312,311,1,0,0,0,313,43,1,0,0,0,314,
        315,3,46,23,0,315,316,3,44,22,0,316,319,1,0,0,0,317,319,1,0,0,0,
        318,314,1,0,0,0,318,317,1,0,0,0,319,45,1,0,0,0,320,321,5,36,0,0,
        321,322,3,10,5,0,322,323,3,48,24,0,323,324,5,63,0,0,324,330,1,0,
        0,0,325,326,3,10,5,0,326,327,3,48,24,0,327,328,5,63,0,0,328,330,
        1,0,0,0,329,320,1,0,0,0,329,325,1,0,0,0,330,47,1,0,0,0,331,332,3,
        50,25,0,332,333,5,66,0,0,333,334,3,48,24,0,334,337,1,0,0,0,335,337,
        3,50,25,0,336,331,1,0,0,0,336,335,1,0,0,0,337,49,1,0,0,0,338,339,
        5,40,0,0,339,340,5,1,0,0,340,343,3,84,42,0,341,343,5,40,0,0,342,
        338,1,0,0,0,342,341,1,0,0,0,343,51,1,0,0,0,344,345,3,38,19,0,345,
        346,3,52,26,0,346,349,1,0,0,0,347,349,1,0,0,0,348,344,1,0,0,0,348,
        347,1,0,0,0,349,53,1,0,0,0,350,351,3,56,28,0,351,352,5,3,0,0,352,
        353,3,84,42,0,353,354,5,63,0,0,354,55,1,0,0,0,355,366,5,40,0,0,356,
        357,5,35,0,0,357,358,5,65,0,0,358,366,5,40,0,0,359,360,5,40,0,0,
        360,361,5,65,0,0,361,366,5,40,0,0,362,366,3,58,29,0,363,364,5,68,
        0,0,364,366,5,40,0,0,365,355,1,0,0,0,365,356,1,0,0,0,365,359,1,0,
        0,0,365,362,1,0,0,0,365,363,1,0,0,0,366,57,1,0,0,0,367,368,5,40,
        0,0,368,369,5,57,0,0,369,370,5,40,0,0,370,371,5,58,0,0,371,59,1,
        0,0,0,372,373,5,24,0,0,373,374,3,84,42,0,374,375,5,28,0,0,375,376,
        3,38,19,0,376,386,1,0,0,0,377,378,5,24,0,0,378,379,3,84,42,0,379,
        380,5,28,0,0,380,381,3,38,19,0,381,382,5,63,0,0,382,383,5,21,0,0,
        383,384,3,38,19,0,384,386,1,0,0,0,385,372,1,0,0,0,385,377,1,0,0,
        0,386,61,1,0,0,0,387,388,5,29,0,0,388,389,5,40,0,0,389,390,5,3,0,
        0,390,391,3,84,42,0,391,392,5,38,0,0,392,393,3,84,42,0,393,394,5,
        20,0,0,394,395,3,38,19,0,395,406,1,0,0,0,396,397,5,29,0,0,397,398,
        5,40,0,0,398,399,5,3,0,0,399,400,3,84,42,0,400,401,5,39,0,0,401,
        402,3,84,42,0,402,403,5,20,0,0,403,404,3,38,19,0,404,406,1,0,0,0,
        405,387,1,0,0,0,405,396,1,0,0,0,406,63,1,0,0,0,407,408,5,17,0,0,
        408,409,5,63,0,0,409,65,1,0,0,0,410,411,5,19,0,0,411,412,5,63,0,
        0,412,67,1,0,0,0,413,414,5,30,0,0,414,415,3,84,42,0,415,416,5,63,
        0,0,416,69,1,0,0,0,417,422,3,72,36,0,418,422,3,74,37,0,419,422,3,
        78,39,0,420,422,3,80,40,0,421,417,1,0,0,0,421,418,1,0,0,0,421,419,
        1,0,0,0,421,420,1,0,0,0,422,71,1,0,0,0,423,424,7,2,0,0,424,73,1,
        0,0,0,425,426,3,76,38,0,426,427,5,57,0,0,427,428,5,10,0,0,428,429,
        5,58,0,0,429,75,1,0,0,0,430,431,7,3,0,0,431,77,1,0,0,0,432,433,5,
        40,0,0,433,79,1,0,0,0,434,435,3,20,10,0,435,436,5,68,0,0,436,81,
        1,0,0,0,437,441,3,72,36,0,438,441,3,74,37,0,439,441,3,78,39,0,440,
        437,1,0,0,0,440,438,1,0,0,0,440,439,1,0,0,0,441,83,1,0,0,0,442,443,
        3,86,43,0,443,85,1,0,0,0,444,445,3,90,45,0,445,446,3,88,44,0,446,
        87,1,0,0,0,447,448,5,53,0,0,448,457,3,90,45,0,449,450,5,54,0,0,450,
        457,3,90,45,0,451,452,5,43,0,0,452,457,3,90,45,0,453,454,5,44,0,
        0,454,457,3,90,45,0,455,457,1,0,0,0,456,447,1,0,0,0,456,449,1,0,
        0,0,456,451,1,0,0,0,456,453,1,0,0,0,456,455,1,0,0,0,457,89,1,0,0,
        0,458,459,3,94,47,0,459,460,3,92,46,0,460,91,1,0,0,0,461,462,5,42,
        0,0,462,467,3,94,47,0,463,464,5,41,0,0,464,467,3,94,47,0,465,467,
        1,0,0,0,466,461,1,0,0,0,466,463,1,0,0,0,466,465,1,0,0,0,467,93,1,
        0,0,0,468,469,6,47,-1,0,469,470,3,96,48,0,470,479,1,0,0,0,471,472,
        10,3,0,0,472,473,5,45,0,0,473,478,3,96,48,0,474,475,10,2,0,0,475,
        476,5,46,0,0,476,478,3,96,48,0,477,471,1,0,0,0,477,474,1,0,0,0,478,
        481,1,0,0,0,479,477,1,0,0,0,479,480,1,0,0,0,480,95,1,0,0,0,481,479,
        1,0,0,0,482,483,6,48,-1,0,483,484,3,98,49,0,484,493,1,0,0,0,485,
        486,10,3,0,0,486,487,5,47,0,0,487,492,3,98,49,0,488,489,10,2,0,0,
        489,490,5,48,0,0,490,492,3,98,49,0,491,485,1,0,0,0,491,488,1,0,0,
        0,492,495,1,0,0,0,493,491,1,0,0,0,493,494,1,0,0,0,494,97,1,0,0,0,
        495,493,1,0,0,0,496,497,6,49,-1,0,497,498,3,100,50,0,498,513,1,0,
        0,0,499,500,10,5,0,0,500,501,5,49,0,0,501,512,3,100,50,0,502,503,
        10,4,0,0,503,504,5,50,0,0,504,512,3,100,50,0,505,506,10,3,0,0,506,
        507,5,51,0,0,507,512,3,100,50,0,508,509,10,2,0,0,509,510,5,52,0,
        0,510,512,3,100,50,0,511,499,1,0,0,0,511,502,1,0,0,0,511,505,1,0,
        0,0,511,508,1,0,0,0,512,515,1,0,0,0,513,511,1,0,0,0,513,514,1,0,
        0,0,514,99,1,0,0,0,515,513,1,0,0,0,516,517,6,50,-1,0,517,518,3,102,
        51,0,518,524,1,0,0,0,519,520,10,2,0,0,520,521,5,56,0,0,521,523,3,
        102,51,0,522,519,1,0,0,0,523,526,1,0,0,0,524,522,1,0,0,0,524,525,
        1,0,0,0,525,101,1,0,0,0,526,524,1,0,0,0,527,528,5,55,0,0,528,531,
        3,102,51,0,529,531,3,104,52,0,530,527,1,0,0,0,530,529,1,0,0,0,531,
        103,1,0,0,0,532,533,5,47,0,0,533,538,3,104,52,0,534,535,5,48,0,0,
        535,538,3,104,52,0,536,538,3,106,53,0,537,532,1,0,0,0,537,534,1,
        0,0,0,537,536,1,0,0,0,538,105,1,0,0,0,539,540,3,112,56,0,540,541,
        3,108,54,0,541,107,1,0,0,0,542,543,3,110,55,0,543,544,3,108,54,0,
        544,547,1,0,0,0,545,547,1,0,0,0,546,542,1,0,0,0,546,545,1,0,0,0,
        547,109,1,0,0,0,548,549,5,57,0,0,549,550,3,84,42,0,550,551,5,58,
        0,0,551,111,1,0,0,0,552,553,3,118,59,0,553,554,3,114,57,0,554,113,
        1,0,0,0,555,556,5,65,0,0,556,557,3,116,58,0,557,558,3,114,57,0,558,
        561,1,0,0,0,559,561,1,0,0,0,560,555,1,0,0,0,560,559,1,0,0,0,561,
        115,1,0,0,0,562,563,5,40,0,0,563,564,5,61,0,0,564,565,3,124,62,0,
        565,566,5,62,0,0,566,569,1,0,0,0,567,569,5,40,0,0,568,562,1,0,0,
        0,568,567,1,0,0,0,569,117,1,0,0,0,570,571,5,26,0,0,571,575,3,118,
        59,0,572,575,3,120,60,0,573,575,3,122,61,0,574,570,1,0,0,0,574,572,
        1,0,0,0,574,573,1,0,0,0,575,119,1,0,0,0,576,577,5,26,0,0,577,578,
        5,40,0,0,578,579,5,61,0,0,579,580,3,124,62,0,580,581,5,62,0,0,581,
        121,1,0,0,0,582,583,7,4,0,0,583,123,1,0,0,0,584,587,3,126,63,0,585,
        587,1,0,0,0,586,584,1,0,0,0,586,585,1,0,0,0,587,125,1,0,0,0,588,
        589,3,128,64,0,589,590,5,66,0,0,590,591,3,126,63,0,591,594,1,0,0,
        0,592,594,3,128,64,0,593,588,1,0,0,0,593,592,1,0,0,0,594,127,1,0,
        0,0,595,596,7,5,0,0,596,129,1,0,0,0,42,133,151,157,161,189,198,204,
        234,240,246,253,262,267,300,312,318,329,336,342,348,365,385,405,
        421,440,456,466,477,479,491,493,511,513,524,530,537,546,560,568,
        574,586,593
    ]

class OPLangParser ( Parser ):

    grammarFileName = "OPLang.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'='", "'other'", "':='", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "'boolean'", 
                     "'break'", "'class'", "'continue'", "'do'", "'else'", 
                     "'extends'", "'float'", "'if'", "'int'", "'new'", "'string'", 
                     "'then'", "'for'", "'return'", "'true'", "'false'", 
                     "'void'", "'nil'", "'this'", "'final'", "'static'", 
                     "'to'", "'downto'", "<INVALID>", "'!='", "'=='", "'<='", 
                     "'>='", "'&&'", "'||'", "'+'", "'-'", "'*'", "'/'", 
                     "'\\'", "'%'", "'<'", "'>'", "'!'", "'^'", "'['", "']'", 
                     "'{'", "'}'", "'('", "')'", "';'", "':'", "'.'", "','", 
                     "'~'", "'&'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "WS", "LINE_COMMENT", "BLOCK_COMMENT", "ILLEGAL_ESCAPE", 
                      "UNCLOSE_STRING", "STRING_LIT", "INT_LIT", "FLOAT_LIT", 
                      "BOOL_LIT", "ARRAY_LIT", "LITERAL_LIST", "LITERAL", 
                      "BOOLEAN", "BREAK", "CLASS", "CONTINUE", "DO", "ELSE", 
                      "EXTENDS", "FLOAT", "IF", "INT", "NEW", "STRING", 
                      "THEN", "FOR", "RETURN", "TRUE", "FALSE", "VOID", 
                      "NIL", "THIS", "FINAL", "STATIC", "TO", "DOWNTO", 
                      "ID", "NOT_EQUAL", "EQUAL", "LESS_OR_EQUAL", "GREATER_OR_EQUAL", 
                      "AND", "OR", "PLUS", "MINUS", "MUL", "DIV", "INT_DIV", 
                      "MOD", "LESS_THAN", "GREATER_THAN", "NOT", "CONCAT", 
                      "LEFT_SQUARE_BRACKET", "RIGHT_SQUARE_BRACKET", "LEFT_PARENTHESIS", 
                      "RIGHT_PARENTHESIS", "LEFT_BRACKET", "RIGHT_BRACKET", 
                      "SEMICOLON", "COLON", "DOT", "COMMA", "TILDE", "AMPERSAND", 
                      "ERROR_CHAR", "ID_list" ]

    RULE_program = 0
    RULE_class_declare = 1
    RULE_member_list = 2
    RULE_member = 3
    RULE_attribute_declare = 4
    RULE_type_declare = 5
    RULE_attribute_list = 6
    RULE_attribute_name = 7
    RULE_method_declare = 8
    RULE_return_type = 9
    RULE_base_type = 10
    RULE_parameter_list = 11
    RULE_parameter_prime = 12
    RULE_parameter = 13
    RULE_constructor = 14
    RULE_default_constructor = 15
    RULE_copy_constructor = 16
    RULE_user_defined_constructor = 17
    RULE_destructor = 18
    RULE_statement = 19
    RULE_block_statement = 20
    RULE_block_body = 21
    RULE_variable_declare_list = 22
    RULE_variable_declare = 23
    RULE_variable_list = 24
    RULE_variable_name = 25
    RULE_statement_list = 26
    RULE_assignment_statement = 27
    RULE_lhs = 28
    RULE_array_element = 29
    RULE_if_statement = 30
    RULE_for_statement = 31
    RULE_break_statement = 32
    RULE_continue_statement = 33
    RULE_return_statement = 34
    RULE_type = 35
    RULE_primitive_type = 36
    RULE_array_type = 37
    RULE_element_type = 38
    RULE_class_type = 39
    RULE_reference_type = 40
    RULE_baseType = 41
    RULE_expression = 42
    RULE_relational_1 = 43
    RULE_relational_1_tail = 44
    RULE_relational_2 = 45
    RULE_relational_2_tail = 46
    RULE_boolean_1 = 47
    RULE_arithmetic_1 = 48
    RULE_arithmetic_2 = 49
    RULE_string_1 = 50
    RULE_boolean_2 = 51
    RULE_arithmetic_3 = 52
    RULE_index_1 = 53
    RULE_postfix_list = 54
    RULE_postfix = 55
    RULE_member_access_1 = 56
    RULE_member_access_1_tail = 57
    RULE_tail = 58
    RULE_object_creation_1 = 59
    RULE_object_creation_tail = 60
    RULE_primary = 61
    RULE_expression_list = 62
    RULE_argument_list = 63
    RULE_argument = 64

    ruleNames =  [ "program", "class_declare", "member_list", "member", 
                   "attribute_declare", "type_declare", "attribute_list", 
                   "attribute_name", "method_declare", "return_type", "base_type", 
                   "parameter_list", "parameter_prime", "parameter", "constructor", 
                   "default_constructor", "copy_constructor", "user_defined_constructor", 
                   "destructor", "statement", "block_statement", "block_body", 
                   "variable_declare_list", "variable_declare", "variable_list", 
                   "variable_name", "statement_list", "assignment_statement", 
                   "lhs", "array_element", "if_statement", "for_statement", 
                   "break_statement", "continue_statement", "return_statement", 
                   "type", "primitive_type", "array_type", "element_type", 
                   "class_type", "reference_type", "baseType", "expression", 
                   "relational_1", "relational_1_tail", "relational_2", 
                   "relational_2_tail", "boolean_1", "arithmetic_1", "arithmetic_2", 
                   "string_1", "boolean_2", "arithmetic_3", "index_1", "postfix_list", 
                   "postfix", "member_access_1", "member_access_1_tail", 
                   "tail", "object_creation_1", "object_creation_tail", 
                   "primary", "expression_list", "argument_list", "argument" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    WS=4
    LINE_COMMENT=5
    BLOCK_COMMENT=6
    ILLEGAL_ESCAPE=7
    UNCLOSE_STRING=8
    STRING_LIT=9
    INT_LIT=10
    FLOAT_LIT=11
    BOOL_LIT=12
    ARRAY_LIT=13
    LITERAL_LIST=14
    LITERAL=15
    BOOLEAN=16
    BREAK=17
    CLASS=18
    CONTINUE=19
    DO=20
    ELSE=21
    EXTENDS=22
    FLOAT=23
    IF=24
    INT=25
    NEW=26
    STRING=27
    THEN=28
    FOR=29
    RETURN=30
    TRUE=31
    FALSE=32
    VOID=33
    NIL=34
    THIS=35
    FINAL=36
    STATIC=37
    TO=38
    DOWNTO=39
    ID=40
    NOT_EQUAL=41
    EQUAL=42
    LESS_OR_EQUAL=43
    GREATER_OR_EQUAL=44
    AND=45
    OR=46
    PLUS=47
    MINUS=48
    MUL=49
    DIV=50
    INT_DIV=51
    MOD=52
    LESS_THAN=53
    GREATER_THAN=54
    NOT=55
    CONCAT=56
    LEFT_SQUARE_BRACKET=57
    RIGHT_SQUARE_BRACKET=58
    LEFT_PARENTHESIS=59
    RIGHT_PARENTHESIS=60
    LEFT_BRACKET=61
    RIGHT_BRACKET=62
    SEMICOLON=63
    COLON=64
    DOT=65
    COMMA=66
    TILDE=67
    AMPERSAND=68
    ERROR_CHAR=69
    ID_list=70

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.1")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(OPLangParser.EOF, 0)

        def class_declare(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.Class_declareContext)
            else:
                return self.getTypedRuleContext(OPLangParser.Class_declareContext,i)


        def getRuleIndex(self):
            return OPLangParser.RULE_program




    def program(self):

        localctx = OPLangParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 131 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 130
                self.class_declare()
                self.state = 133 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==18):
                    break

            self.state = 135
            self.match(OPLangParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Class_declareContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CLASS(self):
            return self.getToken(OPLangParser.CLASS, 0)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.ID)
            else:
                return self.getToken(OPLangParser.ID, i)

        def EXTENDS(self):
            return self.getToken(OPLangParser.EXTENDS, 0)

        def LEFT_PARENTHESIS(self):
            return self.getToken(OPLangParser.LEFT_PARENTHESIS, 0)

        def member_list(self):
            return self.getTypedRuleContext(OPLangParser.Member_listContext,0)


        def RIGHT_PARENTHESIS(self):
            return self.getToken(OPLangParser.RIGHT_PARENTHESIS, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_class_declare




    def class_declare(self):

        localctx = OPLangParser.Class_declareContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_class_declare)
        try:
            self.state = 151
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,1,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 137
                self.match(OPLangParser.CLASS)
                self.state = 138
                self.match(OPLangParser.ID)
                self.state = 139
                self.match(OPLangParser.EXTENDS)
                self.state = 140
                self.match(OPLangParser.ID)
                self.state = 141
                self.match(OPLangParser.LEFT_PARENTHESIS)
                self.state = 142
                self.member_list()
                self.state = 143
                self.match(OPLangParser.RIGHT_PARENTHESIS)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 145
                self.match(OPLangParser.CLASS)
                self.state = 146
                self.match(OPLangParser.ID)
                self.state = 147
                self.match(OPLangParser.LEFT_PARENTHESIS)
                self.state = 148
                self.member_list()
                self.state = 149
                self.match(OPLangParser.RIGHT_PARENTHESIS)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Member_listContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def member(self):
            return self.getTypedRuleContext(OPLangParser.MemberContext,0)


        def member_list(self):
            return self.getTypedRuleContext(OPLangParser.Member_listContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_member_list




    def member_list(self):

        localctx = OPLangParser.Member_listContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_member_list)
        try:
            self.state = 157
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [16, 23, 25, 27, 33, 36, 37, 40]:
                self.enterOuterAlt(localctx, 1)
                self.state = 153
                self.member()
                self.state = 154
                self.member_list()
                pass
            elif token in [60]:
                self.enterOuterAlt(localctx, 2)

                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MemberContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def attribute_declare(self):
            return self.getTypedRuleContext(OPLangParser.Attribute_declareContext,0)


        def method_declare(self):
            return self.getTypedRuleContext(OPLangParser.Method_declareContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_member




    def member(self):

        localctx = OPLangParser.MemberContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_member)
        try:
            self.state = 161
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,3,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 159
                self.attribute_declare()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 160
                self.method_declare()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Attribute_declareContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FINAL(self):
            return self.getToken(OPLangParser.FINAL, 0)

        def STATIC(self):
            return self.getToken(OPLangParser.STATIC, 0)

        def type_declare(self):
            return self.getTypedRuleContext(OPLangParser.Type_declareContext,0)


        def attribute_list(self):
            return self.getTypedRuleContext(OPLangParser.Attribute_listContext,0)


        def SEMICOLON(self):
            return self.getToken(OPLangParser.SEMICOLON, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_attribute_declare




    def attribute_declare(self):

        localctx = OPLangParser.Attribute_declareContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_attribute_declare)
        try:
            self.state = 189
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,4,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 163
                self.match(OPLangParser.FINAL)
                self.state = 164
                self.match(OPLangParser.STATIC)
                self.state = 165
                self.type_declare()
                self.state = 166
                self.attribute_list()
                self.state = 167
                self.match(OPLangParser.SEMICOLON)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 169
                self.match(OPLangParser.STATIC)
                self.state = 170
                self.match(OPLangParser.FINAL)
                self.state = 171
                self.type_declare()
                self.state = 172
                self.attribute_list()
                self.state = 173
                self.match(OPLangParser.SEMICOLON)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 175
                self.match(OPLangParser.FINAL)
                self.state = 176
                self.type_declare()
                self.state = 177
                self.attribute_list()
                self.state = 178
                self.match(OPLangParser.SEMICOLON)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 180
                self.match(OPLangParser.STATIC)
                self.state = 181
                self.type_declare()
                self.state = 182
                self.attribute_list()
                self.state = 183
                self.match(OPLangParser.SEMICOLON)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 185
                self.type_declare()
                self.state = 186
                self.attribute_list()
                self.state = 187
                self.match(OPLangParser.SEMICOLON)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Type_declareContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INT(self):
            return self.getToken(OPLangParser.INT, 0)

        def FLOAT(self):
            return self.getToken(OPLangParser.FLOAT, 0)

        def BOOLEAN(self):
            return self.getToken(OPLangParser.BOOLEAN, 0)

        def STRING(self):
            return self.getToken(OPLangParser.STRING, 0)

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_type_declare




    def type_declare(self):

        localctx = OPLangParser.Type_declareContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_type_declare)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 191
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 1099687854080) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Attribute_listContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def attribute_name(self):
            return self.getTypedRuleContext(OPLangParser.Attribute_nameContext,0)


        def COMMA(self):
            return self.getToken(OPLangParser.COMMA, 0)

        def attribute_list(self):
            return self.getTypedRuleContext(OPLangParser.Attribute_listContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_attribute_list




    def attribute_list(self):

        localctx = OPLangParser.Attribute_listContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_attribute_list)
        try:
            self.state = 198
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,5,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 193
                self.attribute_name()
                self.state = 194
                self.match(OPLangParser.COMMA)
                self.state = 195
                self.attribute_list()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 197
                self.attribute_name()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Attribute_nameContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def expression(self):
            return self.getTypedRuleContext(OPLangParser.ExpressionContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_attribute_name




    def attribute_name(self):

        localctx = OPLangParser.Attribute_nameContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_attribute_name)
        try:
            self.state = 204
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,6,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 200
                self.match(OPLangParser.ID)
                self.state = 201
                self.match(OPLangParser.T__0)
                self.state = 202
                self.expression()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 203
                self.match(OPLangParser.ID)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Method_declareContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def STATIC(self):
            return self.getToken(OPLangParser.STATIC, 0)

        def return_type(self):
            return self.getTypedRuleContext(OPLangParser.Return_typeContext,0)


        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def LEFT_BRACKET(self):
            return self.getToken(OPLangParser.LEFT_BRACKET, 0)

        def parameter_list(self):
            return self.getTypedRuleContext(OPLangParser.Parameter_listContext,0)


        def RIGHT_BRACKET(self):
            return self.getToken(OPLangParser.RIGHT_BRACKET, 0)

        def block_statement(self):
            return self.getTypedRuleContext(OPLangParser.Block_statementContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_method_declare




    def method_declare(self):

        localctx = OPLangParser.Method_declareContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_method_declare)
        try:
            self.state = 234
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,7,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 206
                self.match(OPLangParser.STATIC)
                self.state = 207
                self.return_type()
                self.state = 208
                self.match(OPLangParser.ID)
                self.state = 209
                self.match(OPLangParser.LEFT_BRACKET)
                self.state = 210
                self.parameter_list()
                self.state = 211
                self.match(OPLangParser.RIGHT_BRACKET)
                self.state = 212
                self.block_statement()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 214
                self.match(OPLangParser.STATIC)
                self.state = 215
                self.return_type()
                self.state = 216
                self.match(OPLangParser.ID)
                self.state = 217
                self.match(OPLangParser.LEFT_BRACKET)
                self.state = 218
                self.match(OPLangParser.RIGHT_BRACKET)
                self.state = 219
                self.block_statement()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 221
                self.return_type()
                self.state = 222
                self.match(OPLangParser.ID)
                self.state = 223
                self.match(OPLangParser.LEFT_BRACKET)
                self.state = 224
                self.parameter_list()
                self.state = 225
                self.match(OPLangParser.RIGHT_BRACKET)
                self.state = 226
                self.block_statement()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 228
                self.return_type()
                self.state = 229
                self.match(OPLangParser.ID)
                self.state = 230
                self.match(OPLangParser.LEFT_BRACKET)
                self.state = 231
                self.match(OPLangParser.RIGHT_BRACKET)
                self.state = 232
                self.block_statement()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Return_typeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def base_type(self):
            return self.getTypedRuleContext(OPLangParser.Base_typeContext,0)


        def AMPERSAND(self):
            return self.getToken(OPLangParser.AMPERSAND, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_return_type




    def return_type(self):

        localctx = OPLangParser.Return_typeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_return_type)
        try:
            self.state = 240
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,8,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 236
                self.base_type()
                self.state = 237
                self.match(OPLangParser.AMPERSAND)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 239
                self.base_type()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Base_typeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INT(self):
            return self.getToken(OPLangParser.INT, 0)

        def FLOAT(self):
            return self.getToken(OPLangParser.FLOAT, 0)

        def BOOLEAN(self):
            return self.getToken(OPLangParser.BOOLEAN, 0)

        def STRING(self):
            return self.getToken(OPLangParser.STRING, 0)

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def VOID(self):
            return self.getToken(OPLangParser.VOID, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_base_type




    def base_type(self):

        localctx = OPLangParser.Base_typeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_base_type)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 242
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 1108277788672) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Parameter_listContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def parameter_prime(self):
            return self.getTypedRuleContext(OPLangParser.Parameter_primeContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_parameter_list




    def parameter_list(self):

        localctx = OPLangParser.Parameter_listContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_parameter_list)
        try:
            self.state = 246
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [16, 23, 25, 27, 33, 40]:
                self.enterOuterAlt(localctx, 1)
                self.state = 244
                self.parameter_prime()
                pass
            elif token in [62]:
                self.enterOuterAlt(localctx, 2)

                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Parameter_primeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def parameter(self):
            return self.getTypedRuleContext(OPLangParser.ParameterContext,0)


        def SEMICOLON(self):
            return self.getToken(OPLangParser.SEMICOLON, 0)

        def parameter_prime(self):
            return self.getTypedRuleContext(OPLangParser.Parameter_primeContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_parameter_prime




    def parameter_prime(self):

        localctx = OPLangParser.Parameter_primeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_parameter_prime)
        try:
            self.state = 253
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,10,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 248
                self.parameter()
                self.state = 249
                self.match(OPLangParser.SEMICOLON)
                self.state = 250
                self.parameter_prime()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 252
                self.parameter()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParameterContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def base_type(self):
            return self.getTypedRuleContext(OPLangParser.Base_typeContext,0)


        def AMPERSAND(self):
            return self.getToken(OPLangParser.AMPERSAND, 0)

        def ID_list(self):
            return self.getToken(OPLangParser.ID_list, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_parameter




    def parameter(self):

        localctx = OPLangParser.ParameterContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_parameter)
        try:
            self.state = 262
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,11,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 255
                self.base_type()
                self.state = 256
                self.match(OPLangParser.AMPERSAND)
                self.state = 257
                self.match(OPLangParser.ID_list)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 259
                self.base_type()
                self.state = 260
                self.match(OPLangParser.ID_list)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConstructorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def default_constructor(self):
            return self.getTypedRuleContext(OPLangParser.Default_constructorContext,0)


        def copy_constructor(self):
            return self.getTypedRuleContext(OPLangParser.Copy_constructorContext,0)


        def user_defined_constructor(self):
            return self.getTypedRuleContext(OPLangParser.User_defined_constructorContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_constructor




    def constructor(self):

        localctx = OPLangParser.ConstructorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_constructor)
        try:
            self.state = 267
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,12,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 264
                self.default_constructor()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 265
                self.copy_constructor()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 266
                self.user_defined_constructor()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Default_constructorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def LEFT_BRACKET(self):
            return self.getToken(OPLangParser.LEFT_BRACKET, 0)

        def RIGHT_BRACKET(self):
            return self.getToken(OPLangParser.RIGHT_BRACKET, 0)

        def block_statement(self):
            return self.getTypedRuleContext(OPLangParser.Block_statementContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_default_constructor




    def default_constructor(self):

        localctx = OPLangParser.Default_constructorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_default_constructor)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 269
            self.match(OPLangParser.ID)
            self.state = 270
            self.match(OPLangParser.LEFT_BRACKET)
            self.state = 271
            self.match(OPLangParser.RIGHT_BRACKET)
            self.state = 272
            self.block_statement()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Copy_constructorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.ID)
            else:
                return self.getToken(OPLangParser.ID, i)

        def LEFT_BRACKET(self):
            return self.getToken(OPLangParser.LEFT_BRACKET, 0)

        def RIGHT_BRACKET(self):
            return self.getToken(OPLangParser.RIGHT_BRACKET, 0)

        def block_statement(self):
            return self.getTypedRuleContext(OPLangParser.Block_statementContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_copy_constructor




    def copy_constructor(self):

        localctx = OPLangParser.Copy_constructorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_copy_constructor)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 274
            self.match(OPLangParser.ID)
            self.state = 275
            self.match(OPLangParser.LEFT_BRACKET)
            self.state = 276
            self.match(OPLangParser.ID)
            self.state = 277
            self.match(OPLangParser.T__1)
            self.state = 278
            self.match(OPLangParser.RIGHT_BRACKET)
            self.state = 279
            self.block_statement()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class User_defined_constructorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def LEFT_BRACKET(self):
            return self.getToken(OPLangParser.LEFT_BRACKET, 0)

        def parameter_list(self):
            return self.getTypedRuleContext(OPLangParser.Parameter_listContext,0)


        def RIGHT_BRACKET(self):
            return self.getToken(OPLangParser.RIGHT_BRACKET, 0)

        def block_statement(self):
            return self.getTypedRuleContext(OPLangParser.Block_statementContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_user_defined_constructor




    def user_defined_constructor(self):

        localctx = OPLangParser.User_defined_constructorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_user_defined_constructor)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 281
            self.match(OPLangParser.ID)
            self.state = 282
            self.match(OPLangParser.LEFT_BRACKET)
            self.state = 283
            self.parameter_list()
            self.state = 284
            self.match(OPLangParser.RIGHT_BRACKET)
            self.state = 285
            self.block_statement()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DestructorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def TILDE(self):
            return self.getToken(OPLangParser.TILDE, 0)

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def LEFT_BRACKET(self):
            return self.getToken(OPLangParser.LEFT_BRACKET, 0)

        def RIGHT_BRACKET(self):
            return self.getToken(OPLangParser.RIGHT_BRACKET, 0)

        def block_statement(self):
            return self.getTypedRuleContext(OPLangParser.Block_statementContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_destructor




    def destructor(self):

        localctx = OPLangParser.DestructorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_destructor)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 287
            self.match(OPLangParser.TILDE)
            self.state = 288
            self.match(OPLangParser.ID)
            self.state = 289
            self.match(OPLangParser.LEFT_BRACKET)
            self.state = 290
            self.match(OPLangParser.RIGHT_BRACKET)
            self.state = 291
            self.block_statement()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def block_statement(self):
            return self.getTypedRuleContext(OPLangParser.Block_statementContext,0)


        def assignment_statement(self):
            return self.getTypedRuleContext(OPLangParser.Assignment_statementContext,0)


        def if_statement(self):
            return self.getTypedRuleContext(OPLangParser.If_statementContext,0)


        def for_statement(self):
            return self.getTypedRuleContext(OPLangParser.For_statementContext,0)


        def break_statement(self):
            return self.getTypedRuleContext(OPLangParser.Break_statementContext,0)


        def continue_statement(self):
            return self.getTypedRuleContext(OPLangParser.Continue_statementContext,0)


        def return_statement(self):
            return self.getTypedRuleContext(OPLangParser.Return_statementContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_statement




    def statement(self):

        localctx = OPLangParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_statement)
        try:
            self.state = 300
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [59]:
                self.enterOuterAlt(localctx, 1)
                self.state = 293
                self.block_statement()
                pass
            elif token in [35, 40, 68]:
                self.enterOuterAlt(localctx, 2)
                self.state = 294
                self.assignment_statement()
                pass
            elif token in [24]:
                self.enterOuterAlt(localctx, 3)
                self.state = 295
                self.if_statement()
                pass
            elif token in [29]:
                self.enterOuterAlt(localctx, 4)
                self.state = 296
                self.for_statement()
                pass
            elif token in [17]:
                self.enterOuterAlt(localctx, 5)
                self.state = 297
                self.break_statement()
                pass
            elif token in [19]:
                self.enterOuterAlt(localctx, 6)
                self.state = 298
                self.continue_statement()
                pass
            elif token in [30]:
                self.enterOuterAlt(localctx, 7)
                self.state = 299
                self.return_statement()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Block_statementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LEFT_PARENTHESIS(self):
            return self.getToken(OPLangParser.LEFT_PARENTHESIS, 0)

        def block_body(self):
            return self.getTypedRuleContext(OPLangParser.Block_bodyContext,0)


        def RIGHT_PARENTHESIS(self):
            return self.getToken(OPLangParser.RIGHT_PARENTHESIS, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_block_statement




    def block_statement(self):

        localctx = OPLangParser.Block_statementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_block_statement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 302
            self.match(OPLangParser.LEFT_PARENTHESIS)
            self.state = 303
            self.block_body()
            self.state = 304
            self.match(OPLangParser.RIGHT_PARENTHESIS)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Block_bodyContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def variable_declare_list(self):
            return self.getTypedRuleContext(OPLangParser.Variable_declare_listContext,0)


        def statement_list(self):
            return self.getTypedRuleContext(OPLangParser.Statement_listContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_block_body




    def block_body(self):

        localctx = OPLangParser.Block_bodyContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_block_body)
        try:
            self.state = 312
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,14,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 306
                self.variable_declare_list()
                self.state = 307
                self.statement_list()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 309
                self.variable_declare_list()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 310
                self.statement_list()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)

                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Variable_declare_listContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def variable_declare(self):
            return self.getTypedRuleContext(OPLangParser.Variable_declareContext,0)


        def variable_declare_list(self):
            return self.getTypedRuleContext(OPLangParser.Variable_declare_listContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_variable_declare_list




    def variable_declare_list(self):

        localctx = OPLangParser.Variable_declare_listContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_variable_declare_list)
        try:
            self.state = 318
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,15,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 314
                self.variable_declare()
                self.state = 315
                self.variable_declare_list()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)

                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Variable_declareContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FINAL(self):
            return self.getToken(OPLangParser.FINAL, 0)

        def type_declare(self):
            return self.getTypedRuleContext(OPLangParser.Type_declareContext,0)


        def variable_list(self):
            return self.getTypedRuleContext(OPLangParser.Variable_listContext,0)


        def SEMICOLON(self):
            return self.getToken(OPLangParser.SEMICOLON, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_variable_declare




    def variable_declare(self):

        localctx = OPLangParser.Variable_declareContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_variable_declare)
        try:
            self.state = 329
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [36]:
                self.enterOuterAlt(localctx, 1)
                self.state = 320
                self.match(OPLangParser.FINAL)
                self.state = 321
                self.type_declare()
                self.state = 322
                self.variable_list()
                self.state = 323
                self.match(OPLangParser.SEMICOLON)
                pass
            elif token in [16, 23, 25, 27, 40]:
                self.enterOuterAlt(localctx, 2)
                self.state = 325
                self.type_declare()
                self.state = 326
                self.variable_list()
                self.state = 327
                self.match(OPLangParser.SEMICOLON)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Variable_listContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def variable_name(self):
            return self.getTypedRuleContext(OPLangParser.Variable_nameContext,0)


        def COMMA(self):
            return self.getToken(OPLangParser.COMMA, 0)

        def variable_list(self):
            return self.getTypedRuleContext(OPLangParser.Variable_listContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_variable_list




    def variable_list(self):

        localctx = OPLangParser.Variable_listContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_variable_list)
        try:
            self.state = 336
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,17,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 331
                self.variable_name()
                self.state = 332
                self.match(OPLangParser.COMMA)
                self.state = 333
                self.variable_list()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 335
                self.variable_name()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Variable_nameContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def expression(self):
            return self.getTypedRuleContext(OPLangParser.ExpressionContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_variable_name




    def variable_name(self):

        localctx = OPLangParser.Variable_nameContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_variable_name)
        try:
            self.state = 342
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,18,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 338
                self.match(OPLangParser.ID)
                self.state = 339
                self.match(OPLangParser.T__0)
                self.state = 340
                self.expression()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 341
                self.match(OPLangParser.ID)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Statement_listContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def statement(self):
            return self.getTypedRuleContext(OPLangParser.StatementContext,0)


        def statement_list(self):
            return self.getTypedRuleContext(OPLangParser.Statement_listContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_statement_list




    def statement_list(self):

        localctx = OPLangParser.Statement_listContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_statement_list)
        try:
            self.state = 348
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [17, 19, 24, 29, 30, 35, 40, 59, 68]:
                self.enterOuterAlt(localctx, 1)
                self.state = 344
                self.statement()
                self.state = 345
                self.statement_list()
                pass
            elif token in [60]:
                self.enterOuterAlt(localctx, 2)

                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Assignment_statementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def lhs(self):
            return self.getTypedRuleContext(OPLangParser.LhsContext,0)


        def expression(self):
            return self.getTypedRuleContext(OPLangParser.ExpressionContext,0)


        def SEMICOLON(self):
            return self.getToken(OPLangParser.SEMICOLON, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_assignment_statement




    def assignment_statement(self):

        localctx = OPLangParser.Assignment_statementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 54, self.RULE_assignment_statement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 350
            self.lhs()
            self.state = 351
            self.match(OPLangParser.T__2)
            self.state = 352
            self.expression()
            self.state = 353
            self.match(OPLangParser.SEMICOLON)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LhsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.ID)
            else:
                return self.getToken(OPLangParser.ID, i)

        def THIS(self):
            return self.getToken(OPLangParser.THIS, 0)

        def DOT(self):
            return self.getToken(OPLangParser.DOT, 0)

        def array_element(self):
            return self.getTypedRuleContext(OPLangParser.Array_elementContext,0)


        def AMPERSAND(self):
            return self.getToken(OPLangParser.AMPERSAND, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_lhs




    def lhs(self):

        localctx = OPLangParser.LhsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 56, self.RULE_lhs)
        try:
            self.state = 365
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,20,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 355
                self.match(OPLangParser.ID)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 356
                self.match(OPLangParser.THIS)
                self.state = 357
                self.match(OPLangParser.DOT)
                self.state = 358
                self.match(OPLangParser.ID)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 359
                self.match(OPLangParser.ID)
                self.state = 360
                self.match(OPLangParser.DOT)
                self.state = 361
                self.match(OPLangParser.ID)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 362
                self.array_element()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 363
                self.match(OPLangParser.AMPERSAND)
                self.state = 364
                self.match(OPLangParser.ID)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Array_elementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.ID)
            else:
                return self.getToken(OPLangParser.ID, i)

        def LEFT_SQUARE_BRACKET(self):
            return self.getToken(OPLangParser.LEFT_SQUARE_BRACKET, 0)

        def RIGHT_SQUARE_BRACKET(self):
            return self.getToken(OPLangParser.RIGHT_SQUARE_BRACKET, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_array_element




    def array_element(self):

        localctx = OPLangParser.Array_elementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 58, self.RULE_array_element)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 367
            self.match(OPLangParser.ID)
            self.state = 368
            self.match(OPLangParser.LEFT_SQUARE_BRACKET)
            self.state = 369
            self.match(OPLangParser.ID)
            self.state = 370
            self.match(OPLangParser.RIGHT_SQUARE_BRACKET)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class If_statementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IF(self):
            return self.getToken(OPLangParser.IF, 0)

        def expression(self):
            return self.getTypedRuleContext(OPLangParser.ExpressionContext,0)


        def THEN(self):
            return self.getToken(OPLangParser.THEN, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.StatementContext)
            else:
                return self.getTypedRuleContext(OPLangParser.StatementContext,i)


        def SEMICOLON(self):
            return self.getToken(OPLangParser.SEMICOLON, 0)

        def ELSE(self):
            return self.getToken(OPLangParser.ELSE, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_if_statement




    def if_statement(self):

        localctx = OPLangParser.If_statementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 60, self.RULE_if_statement)
        try:
            self.state = 385
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,21,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 372
                self.match(OPLangParser.IF)
                self.state = 373
                self.expression()
                self.state = 374
                self.match(OPLangParser.THEN)
                self.state = 375
                self.statement()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 377
                self.match(OPLangParser.IF)
                self.state = 378
                self.expression()
                self.state = 379
                self.match(OPLangParser.THEN)
                self.state = 380
                self.statement()
                self.state = 381
                self.match(OPLangParser.SEMICOLON)
                self.state = 382
                self.match(OPLangParser.ELSE)
                self.state = 383
                self.statement()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class For_statementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FOR(self):
            return self.getToken(OPLangParser.FOR, 0)

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(OPLangParser.ExpressionContext,i)


        def TO(self):
            return self.getToken(OPLangParser.TO, 0)

        def DO(self):
            return self.getToken(OPLangParser.DO, 0)

        def statement(self):
            return self.getTypedRuleContext(OPLangParser.StatementContext,0)


        def DOWNTO(self):
            return self.getToken(OPLangParser.DOWNTO, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_for_statement




    def for_statement(self):

        localctx = OPLangParser.For_statementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 62, self.RULE_for_statement)
        try:
            self.state = 405
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,22,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 387
                self.match(OPLangParser.FOR)
                self.state = 388
                self.match(OPLangParser.ID)
                self.state = 389
                self.match(OPLangParser.T__2)
                self.state = 390
                self.expression()
                self.state = 391
                self.match(OPLangParser.TO)
                self.state = 392
                self.expression()
                self.state = 393
                self.match(OPLangParser.DO)
                self.state = 394
                self.statement()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 396
                self.match(OPLangParser.FOR)
                self.state = 397
                self.match(OPLangParser.ID)
                self.state = 398
                self.match(OPLangParser.T__2)
                self.state = 399
                self.expression()
                self.state = 400
                self.match(OPLangParser.DOWNTO)
                self.state = 401
                self.expression()
                self.state = 402
                self.match(OPLangParser.DO)
                self.state = 403
                self.statement()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Break_statementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def BREAK(self):
            return self.getToken(OPLangParser.BREAK, 0)

        def SEMICOLON(self):
            return self.getToken(OPLangParser.SEMICOLON, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_break_statement




    def break_statement(self):

        localctx = OPLangParser.Break_statementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 64, self.RULE_break_statement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 407
            self.match(OPLangParser.BREAK)
            self.state = 408
            self.match(OPLangParser.SEMICOLON)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Continue_statementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CONTINUE(self):
            return self.getToken(OPLangParser.CONTINUE, 0)

        def SEMICOLON(self):
            return self.getToken(OPLangParser.SEMICOLON, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_continue_statement




    def continue_statement(self):

        localctx = OPLangParser.Continue_statementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 66, self.RULE_continue_statement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 410
            self.match(OPLangParser.CONTINUE)
            self.state = 411
            self.match(OPLangParser.SEMICOLON)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Return_statementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def RETURN(self):
            return self.getToken(OPLangParser.RETURN, 0)

        def expression(self):
            return self.getTypedRuleContext(OPLangParser.ExpressionContext,0)


        def SEMICOLON(self):
            return self.getToken(OPLangParser.SEMICOLON, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_return_statement




    def return_statement(self):

        localctx = OPLangParser.Return_statementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 68, self.RULE_return_statement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 413
            self.match(OPLangParser.RETURN)
            self.state = 414
            self.expression()
            self.state = 415
            self.match(OPLangParser.SEMICOLON)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def primitive_type(self):
            return self.getTypedRuleContext(OPLangParser.Primitive_typeContext,0)


        def array_type(self):
            return self.getTypedRuleContext(OPLangParser.Array_typeContext,0)


        def class_type(self):
            return self.getTypedRuleContext(OPLangParser.Class_typeContext,0)


        def reference_type(self):
            return self.getTypedRuleContext(OPLangParser.Reference_typeContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_type




    def type_(self):

        localctx = OPLangParser.TypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 70, self.RULE_type)
        try:
            self.state = 421
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,23,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 417
                self.primitive_type()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 418
                self.array_type()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 419
                self.class_type()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 420
                self.reference_type()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Primitive_typeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INT(self):
            return self.getToken(OPLangParser.INT, 0)

        def FLOAT(self):
            return self.getToken(OPLangParser.FLOAT, 0)

        def BOOLEAN(self):
            return self.getToken(OPLangParser.BOOLEAN, 0)

        def STRING(self):
            return self.getToken(OPLangParser.STRING, 0)

        def VOID(self):
            return self.getToken(OPLangParser.VOID, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_primitive_type




    def primitive_type(self):

        localctx = OPLangParser.Primitive_typeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 72, self.RULE_primitive_type)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 423
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 8766160896) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Array_typeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def element_type(self):
            return self.getTypedRuleContext(OPLangParser.Element_typeContext,0)


        def LEFT_SQUARE_BRACKET(self):
            return self.getToken(OPLangParser.LEFT_SQUARE_BRACKET, 0)

        def INT_LIT(self):
            return self.getToken(OPLangParser.INT_LIT, 0)

        def RIGHT_SQUARE_BRACKET(self):
            return self.getToken(OPLangParser.RIGHT_SQUARE_BRACKET, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_array_type




    def array_type(self):

        localctx = OPLangParser.Array_typeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 74, self.RULE_array_type)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 425
            self.element_type()
            self.state = 426
            self.match(OPLangParser.LEFT_SQUARE_BRACKET)
            self.state = 427
            self.match(OPLangParser.INT_LIT)
            self.state = 428
            self.match(OPLangParser.RIGHT_SQUARE_BRACKET)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Element_typeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INT(self):
            return self.getToken(OPLangParser.INT, 0)

        def FLOAT(self):
            return self.getToken(OPLangParser.FLOAT, 0)

        def BOOLEAN(self):
            return self.getToken(OPLangParser.BOOLEAN, 0)

        def STRING(self):
            return self.getToken(OPLangParser.STRING, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_element_type




    def element_type(self):

        localctx = OPLangParser.Element_typeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 76, self.RULE_element_type)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 430
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 176226304) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Class_typeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_class_type




    def class_type(self):

        localctx = OPLangParser.Class_typeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 78, self.RULE_class_type)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 432
            self.match(OPLangParser.ID)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Reference_typeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def base_type(self):
            return self.getTypedRuleContext(OPLangParser.Base_typeContext,0)


        def AMPERSAND(self):
            return self.getToken(OPLangParser.AMPERSAND, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_reference_type




    def reference_type(self):

        localctx = OPLangParser.Reference_typeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 80, self.RULE_reference_type)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 434
            self.base_type()
            self.state = 435
            self.match(OPLangParser.AMPERSAND)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BaseTypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def primitive_type(self):
            return self.getTypedRuleContext(OPLangParser.Primitive_typeContext,0)


        def array_type(self):
            return self.getTypedRuleContext(OPLangParser.Array_typeContext,0)


        def class_type(self):
            return self.getTypedRuleContext(OPLangParser.Class_typeContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_baseType




    def baseType(self):

        localctx = OPLangParser.BaseTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 82, self.RULE_baseType)
        try:
            self.state = 440
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,24,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 437
                self.primitive_type()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 438
                self.array_type()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 439
                self.class_type()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def relational_1(self):
            return self.getTypedRuleContext(OPLangParser.Relational_1Context,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_expression




    def expression(self):

        localctx = OPLangParser.ExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 84, self.RULE_expression)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 442
            self.relational_1()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Relational_1Context(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def relational_2(self):
            return self.getTypedRuleContext(OPLangParser.Relational_2Context,0)


        def relational_1_tail(self):
            return self.getTypedRuleContext(OPLangParser.Relational_1_tailContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_relational_1




    def relational_1(self):

        localctx = OPLangParser.Relational_1Context(self, self._ctx, self.state)
        self.enterRule(localctx, 86, self.RULE_relational_1)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 444
            self.relational_2()
            self.state = 445
            self.relational_1_tail()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Relational_1_tailContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LESS_THAN(self):
            return self.getToken(OPLangParser.LESS_THAN, 0)

        def relational_2(self):
            return self.getTypedRuleContext(OPLangParser.Relational_2Context,0)


        def GREATER_THAN(self):
            return self.getToken(OPLangParser.GREATER_THAN, 0)

        def LESS_OR_EQUAL(self):
            return self.getToken(OPLangParser.LESS_OR_EQUAL, 0)

        def GREATER_OR_EQUAL(self):
            return self.getToken(OPLangParser.GREATER_OR_EQUAL, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_relational_1_tail




    def relational_1_tail(self):

        localctx = OPLangParser.Relational_1_tailContext(self, self._ctx, self.state)
        self.enterRule(localctx, 88, self.RULE_relational_1_tail)
        try:
            self.state = 456
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [53]:
                self.enterOuterAlt(localctx, 1)
                self.state = 447
                self.match(OPLangParser.LESS_THAN)
                self.state = 448
                self.relational_2()
                pass
            elif token in [54]:
                self.enterOuterAlt(localctx, 2)
                self.state = 449
                self.match(OPLangParser.GREATER_THAN)
                self.state = 450
                self.relational_2()
                pass
            elif token in [43]:
                self.enterOuterAlt(localctx, 3)
                self.state = 451
                self.match(OPLangParser.LESS_OR_EQUAL)
                self.state = 452
                self.relational_2()
                pass
            elif token in [44]:
                self.enterOuterAlt(localctx, 4)
                self.state = 453
                self.match(OPLangParser.GREATER_OR_EQUAL)
                self.state = 454
                self.relational_2()
                pass
            elif token in [20, 28, 38, 39, 58, 63, 66]:
                self.enterOuterAlt(localctx, 5)

                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Relational_2Context(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def boolean_1(self):
            return self.getTypedRuleContext(OPLangParser.Boolean_1Context,0)


        def relational_2_tail(self):
            return self.getTypedRuleContext(OPLangParser.Relational_2_tailContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_relational_2




    def relational_2(self):

        localctx = OPLangParser.Relational_2Context(self, self._ctx, self.state)
        self.enterRule(localctx, 90, self.RULE_relational_2)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 458
            self.boolean_1(0)
            self.state = 459
            self.relational_2_tail()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Relational_2_tailContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EQUAL(self):
            return self.getToken(OPLangParser.EQUAL, 0)

        def boolean_1(self):
            return self.getTypedRuleContext(OPLangParser.Boolean_1Context,0)


        def NOT_EQUAL(self):
            return self.getToken(OPLangParser.NOT_EQUAL, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_relational_2_tail




    def relational_2_tail(self):

        localctx = OPLangParser.Relational_2_tailContext(self, self._ctx, self.state)
        self.enterRule(localctx, 92, self.RULE_relational_2_tail)
        try:
            self.state = 466
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [42]:
                self.enterOuterAlt(localctx, 1)
                self.state = 461
                self.match(OPLangParser.EQUAL)
                self.state = 462
                self.boolean_1(0)
                pass
            elif token in [41]:
                self.enterOuterAlt(localctx, 2)
                self.state = 463
                self.match(OPLangParser.NOT_EQUAL)
                self.state = 464
                self.boolean_1(0)
                pass
            elif token in [20, 28, 38, 39, 43, 44, 53, 54, 58, 63, 66]:
                self.enterOuterAlt(localctx, 3)

                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Boolean_1Context(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def arithmetic_1(self):
            return self.getTypedRuleContext(OPLangParser.Arithmetic_1Context,0)


        def boolean_1(self):
            return self.getTypedRuleContext(OPLangParser.Boolean_1Context,0)


        def AND(self):
            return self.getToken(OPLangParser.AND, 0)

        def OR(self):
            return self.getToken(OPLangParser.OR, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_boolean_1



    def boolean_1(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = OPLangParser.Boolean_1Context(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 94
        self.enterRecursionRule(localctx, 94, self.RULE_boolean_1, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 469
            self.arithmetic_1(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 479
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,28,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 477
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,27,self._ctx)
                    if la_ == 1:
                        localctx = OPLangParser.Boolean_1Context(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_boolean_1)
                        self.state = 471
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 472
                        self.match(OPLangParser.AND)
                        self.state = 473
                        self.arithmetic_1(0)
                        pass

                    elif la_ == 2:
                        localctx = OPLangParser.Boolean_1Context(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_boolean_1)
                        self.state = 474
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 475
                        self.match(OPLangParser.OR)
                        self.state = 476
                        self.arithmetic_1(0)
                        pass

             
                self.state = 481
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,28,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class Arithmetic_1Context(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def arithmetic_2(self):
            return self.getTypedRuleContext(OPLangParser.Arithmetic_2Context,0)


        def arithmetic_1(self):
            return self.getTypedRuleContext(OPLangParser.Arithmetic_1Context,0)


        def PLUS(self):
            return self.getToken(OPLangParser.PLUS, 0)

        def MINUS(self):
            return self.getToken(OPLangParser.MINUS, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_arithmetic_1



    def arithmetic_1(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = OPLangParser.Arithmetic_1Context(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 96
        self.enterRecursionRule(localctx, 96, self.RULE_arithmetic_1, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 483
            self.arithmetic_2(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 493
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,30,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 491
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,29,self._ctx)
                    if la_ == 1:
                        localctx = OPLangParser.Arithmetic_1Context(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_arithmetic_1)
                        self.state = 485
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 486
                        self.match(OPLangParser.PLUS)
                        self.state = 487
                        self.arithmetic_2(0)
                        pass

                    elif la_ == 2:
                        localctx = OPLangParser.Arithmetic_1Context(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_arithmetic_1)
                        self.state = 488
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 489
                        self.match(OPLangParser.MINUS)
                        self.state = 490
                        self.arithmetic_2(0)
                        pass

             
                self.state = 495
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,30,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class Arithmetic_2Context(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def string_1(self):
            return self.getTypedRuleContext(OPLangParser.String_1Context,0)


        def arithmetic_2(self):
            return self.getTypedRuleContext(OPLangParser.Arithmetic_2Context,0)


        def MUL(self):
            return self.getToken(OPLangParser.MUL, 0)

        def DIV(self):
            return self.getToken(OPLangParser.DIV, 0)

        def INT_DIV(self):
            return self.getToken(OPLangParser.INT_DIV, 0)

        def MOD(self):
            return self.getToken(OPLangParser.MOD, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_arithmetic_2



    def arithmetic_2(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = OPLangParser.Arithmetic_2Context(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 98
        self.enterRecursionRule(localctx, 98, self.RULE_arithmetic_2, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 497
            self.string_1(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 513
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,32,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 511
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,31,self._ctx)
                    if la_ == 1:
                        localctx = OPLangParser.Arithmetic_2Context(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_arithmetic_2)
                        self.state = 499
                        if not self.precpred(self._ctx, 5):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 5)")
                        self.state = 500
                        self.match(OPLangParser.MUL)
                        self.state = 501
                        self.string_1(0)
                        pass

                    elif la_ == 2:
                        localctx = OPLangParser.Arithmetic_2Context(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_arithmetic_2)
                        self.state = 502
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 503
                        self.match(OPLangParser.DIV)
                        self.state = 504
                        self.string_1(0)
                        pass

                    elif la_ == 3:
                        localctx = OPLangParser.Arithmetic_2Context(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_arithmetic_2)
                        self.state = 505
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 506
                        self.match(OPLangParser.INT_DIV)
                        self.state = 507
                        self.string_1(0)
                        pass

                    elif la_ == 4:
                        localctx = OPLangParser.Arithmetic_2Context(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_arithmetic_2)
                        self.state = 508
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 509
                        self.match(OPLangParser.MOD)
                        self.state = 510
                        self.string_1(0)
                        pass

             
                self.state = 515
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,32,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class String_1Context(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def boolean_2(self):
            return self.getTypedRuleContext(OPLangParser.Boolean_2Context,0)


        def string_1(self):
            return self.getTypedRuleContext(OPLangParser.String_1Context,0)


        def CONCAT(self):
            return self.getToken(OPLangParser.CONCAT, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_string_1



    def string_1(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = OPLangParser.String_1Context(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 100
        self.enterRecursionRule(localctx, 100, self.RULE_string_1, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 517
            self.boolean_2()
            self._ctx.stop = self._input.LT(-1)
            self.state = 524
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,33,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = OPLangParser.String_1Context(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_string_1)
                    self.state = 519
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 520
                    self.match(OPLangParser.CONCAT)
                    self.state = 521
                    self.boolean_2() 
                self.state = 526
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,33,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class Boolean_2Context(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NOT(self):
            return self.getToken(OPLangParser.NOT, 0)

        def boolean_2(self):
            return self.getTypedRuleContext(OPLangParser.Boolean_2Context,0)


        def arithmetic_3(self):
            return self.getTypedRuleContext(OPLangParser.Arithmetic_3Context,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_boolean_2




    def boolean_2(self):

        localctx = OPLangParser.Boolean_2Context(self, self._ctx, self.state)
        self.enterRule(localctx, 102, self.RULE_boolean_2)
        try:
            self.state = 530
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [55]:
                self.enterOuterAlt(localctx, 1)
                self.state = 527
                self.match(OPLangParser.NOT)
                self.state = 528
                self.boolean_2()
                pass
            elif token in [9, 10, 11, 13, 16, 23, 25, 26, 27, 33, 35, 40, 47, 48]:
                self.enterOuterAlt(localctx, 2)
                self.state = 529
                self.arithmetic_3()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Arithmetic_3Context(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def PLUS(self):
            return self.getToken(OPLangParser.PLUS, 0)

        def arithmetic_3(self):
            return self.getTypedRuleContext(OPLangParser.Arithmetic_3Context,0)


        def MINUS(self):
            return self.getToken(OPLangParser.MINUS, 0)

        def index_1(self):
            return self.getTypedRuleContext(OPLangParser.Index_1Context,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_arithmetic_3




    def arithmetic_3(self):

        localctx = OPLangParser.Arithmetic_3Context(self, self._ctx, self.state)
        self.enterRule(localctx, 104, self.RULE_arithmetic_3)
        try:
            self.state = 537
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [47]:
                self.enterOuterAlt(localctx, 1)
                self.state = 532
                self.match(OPLangParser.PLUS)
                self.state = 533
                self.arithmetic_3()
                pass
            elif token in [48]:
                self.enterOuterAlt(localctx, 2)
                self.state = 534
                self.match(OPLangParser.MINUS)
                self.state = 535
                self.arithmetic_3()
                pass
            elif token in [9, 10, 11, 13, 16, 23, 25, 26, 27, 33, 35, 40]:
                self.enterOuterAlt(localctx, 3)
                self.state = 536
                self.index_1()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Index_1Context(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def member_access_1(self):
            return self.getTypedRuleContext(OPLangParser.Member_access_1Context,0)


        def postfix_list(self):
            return self.getTypedRuleContext(OPLangParser.Postfix_listContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_index_1




    def index_1(self):

        localctx = OPLangParser.Index_1Context(self, self._ctx, self.state)
        self.enterRule(localctx, 106, self.RULE_index_1)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 539
            self.member_access_1()
            self.state = 540
            self.postfix_list()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Postfix_listContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def postfix(self):
            return self.getTypedRuleContext(OPLangParser.PostfixContext,0)


        def postfix_list(self):
            return self.getTypedRuleContext(OPLangParser.Postfix_listContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_postfix_list




    def postfix_list(self):

        localctx = OPLangParser.Postfix_listContext(self, self._ctx, self.state)
        self.enterRule(localctx, 108, self.RULE_postfix_list)
        try:
            self.state = 546
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,36,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 542
                self.postfix()
                self.state = 543
                self.postfix_list()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)

                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PostfixContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LEFT_SQUARE_BRACKET(self):
            return self.getToken(OPLangParser.LEFT_SQUARE_BRACKET, 0)

        def expression(self):
            return self.getTypedRuleContext(OPLangParser.ExpressionContext,0)


        def RIGHT_SQUARE_BRACKET(self):
            return self.getToken(OPLangParser.RIGHT_SQUARE_BRACKET, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_postfix




    def postfix(self):

        localctx = OPLangParser.PostfixContext(self, self._ctx, self.state)
        self.enterRule(localctx, 110, self.RULE_postfix)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 548
            self.match(OPLangParser.LEFT_SQUARE_BRACKET)
            self.state = 549
            self.expression()
            self.state = 550
            self.match(OPLangParser.RIGHT_SQUARE_BRACKET)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Member_access_1Context(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def object_creation_1(self):
            return self.getTypedRuleContext(OPLangParser.Object_creation_1Context,0)


        def member_access_1_tail(self):
            return self.getTypedRuleContext(OPLangParser.Member_access_1_tailContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_member_access_1




    def member_access_1(self):

        localctx = OPLangParser.Member_access_1Context(self, self._ctx, self.state)
        self.enterRule(localctx, 112, self.RULE_member_access_1)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 552
            self.object_creation_1()
            self.state = 553
            self.member_access_1_tail()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Member_access_1_tailContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def DOT(self):
            return self.getToken(OPLangParser.DOT, 0)

        def tail(self):
            return self.getTypedRuleContext(OPLangParser.TailContext,0)


        def member_access_1_tail(self):
            return self.getTypedRuleContext(OPLangParser.Member_access_1_tailContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_member_access_1_tail




    def member_access_1_tail(self):

        localctx = OPLangParser.Member_access_1_tailContext(self, self._ctx, self.state)
        self.enterRule(localctx, 114, self.RULE_member_access_1_tail)
        try:
            self.state = 560
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,37,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 555
                self.match(OPLangParser.DOT)
                self.state = 556
                self.tail()
                self.state = 557
                self.member_access_1_tail()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)

                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TailContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def LEFT_BRACKET(self):
            return self.getToken(OPLangParser.LEFT_BRACKET, 0)

        def expression_list(self):
            return self.getTypedRuleContext(OPLangParser.Expression_listContext,0)


        def RIGHT_BRACKET(self):
            return self.getToken(OPLangParser.RIGHT_BRACKET, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_tail




    def tail(self):

        localctx = OPLangParser.TailContext(self, self._ctx, self.state)
        self.enterRule(localctx, 116, self.RULE_tail)
        try:
            self.state = 568
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,38,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 562
                self.match(OPLangParser.ID)
                self.state = 563
                self.match(OPLangParser.LEFT_BRACKET)
                self.state = 564
                self.expression_list()
                self.state = 565
                self.match(OPLangParser.RIGHT_BRACKET)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 567
                self.match(OPLangParser.ID)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Object_creation_1Context(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NEW(self):
            return self.getToken(OPLangParser.NEW, 0)

        def object_creation_1(self):
            return self.getTypedRuleContext(OPLangParser.Object_creation_1Context,0)


        def object_creation_tail(self):
            return self.getTypedRuleContext(OPLangParser.Object_creation_tailContext,0)


        def primary(self):
            return self.getTypedRuleContext(OPLangParser.PrimaryContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_object_creation_1




    def object_creation_1(self):

        localctx = OPLangParser.Object_creation_1Context(self, self._ctx, self.state)
        self.enterRule(localctx, 118, self.RULE_object_creation_1)
        try:
            self.state = 574
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,39,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 570
                self.match(OPLangParser.NEW)
                self.state = 571
                self.object_creation_1()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 572
                self.object_creation_tail()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 573
                self.primary()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Object_creation_tailContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NEW(self):
            return self.getToken(OPLangParser.NEW, 0)

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def LEFT_BRACKET(self):
            return self.getToken(OPLangParser.LEFT_BRACKET, 0)

        def expression_list(self):
            return self.getTypedRuleContext(OPLangParser.Expression_listContext,0)


        def RIGHT_BRACKET(self):
            return self.getToken(OPLangParser.RIGHT_BRACKET, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_object_creation_tail




    def object_creation_tail(self):

        localctx = OPLangParser.Object_creation_tailContext(self, self._ctx, self.state)
        self.enterRule(localctx, 120, self.RULE_object_creation_tail)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 576
            self.match(OPLangParser.NEW)
            self.state = 577
            self.match(OPLangParser.ID)
            self.state = 578
            self.match(OPLangParser.LEFT_BRACKET)
            self.state = 579
            self.expression_list()
            self.state = 580
            self.match(OPLangParser.RIGHT_BRACKET)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrimaryContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def THIS(self):
            return self.getToken(OPLangParser.THIS, 0)

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def INT_LIT(self):
            return self.getToken(OPLangParser.INT_LIT, 0)

        def FLOAT_LIT(self):
            return self.getToken(OPLangParser.FLOAT_LIT, 0)

        def STRING_LIT(self):
            return self.getToken(OPLangParser.STRING_LIT, 0)

        def ARRAY_LIT(self):
            return self.getToken(OPLangParser.ARRAY_LIT, 0)

        def INT(self):
            return self.getToken(OPLangParser.INT, 0)

        def FLOAT(self):
            return self.getToken(OPLangParser.FLOAT, 0)

        def STRING(self):
            return self.getToken(OPLangParser.STRING, 0)

        def BOOLEAN(self):
            return self.getToken(OPLangParser.BOOLEAN, 0)

        def VOID(self):
            return self.getToken(OPLangParser.VOID, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_primary




    def primary(self):

        localctx = OPLangParser.PrimaryContext(self, self._ctx, self.state)
        self.enterRule(localctx, 122, self.RULE_primary)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 582
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 1142637538816) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Expression_listContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def argument_list(self):
            return self.getTypedRuleContext(OPLangParser.Argument_listContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_expression_list




    def expression_list(self):

        localctx = OPLangParser.Expression_listContext(self, self._ctx, self.state)
        self.enterRule(localctx, 124, self.RULE_expression_list)
        try:
            self.state = 586
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [9, 10, 11, 12, 13, 40]:
                self.enterOuterAlt(localctx, 1)
                self.state = 584
                self.argument_list()
                pass
            elif token in [62]:
                self.enterOuterAlt(localctx, 2)

                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Argument_listContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def argument(self):
            return self.getTypedRuleContext(OPLangParser.ArgumentContext,0)


        def COMMA(self):
            return self.getToken(OPLangParser.COMMA, 0)

        def argument_list(self):
            return self.getTypedRuleContext(OPLangParser.Argument_listContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_argument_list




    def argument_list(self):

        localctx = OPLangParser.Argument_listContext(self, self._ctx, self.state)
        self.enterRule(localctx, 126, self.RULE_argument_list)
        try:
            self.state = 593
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,41,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 588
                self.argument()
                self.state = 589
                self.match(OPLangParser.COMMA)
                self.state = 590
                self.argument_list()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 592
                self.argument()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArgumentContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def INT_LIT(self):
            return self.getToken(OPLangParser.INT_LIT, 0)

        def FLOAT_LIT(self):
            return self.getToken(OPLangParser.FLOAT_LIT, 0)

        def BOOL_LIT(self):
            return self.getToken(OPLangParser.BOOL_LIT, 0)

        def STRING_LIT(self):
            return self.getToken(OPLangParser.STRING_LIT, 0)

        def ARRAY_LIT(self):
            return self.getToken(OPLangParser.ARRAY_LIT, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_argument




    def argument(self):

        localctx = OPLangParser.ArgumentContext(self, self._ctx, self.state)
        self.enterRule(localctx, 128, self.RULE_argument)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 595
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 1099511643648) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[47] = self.boolean_1_sempred
        self._predicates[48] = self.arithmetic_1_sempred
        self._predicates[49] = self.arithmetic_2_sempred
        self._predicates[50] = self.string_1_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def boolean_1_sempred(self, localctx:Boolean_1Context, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 3)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 2)
         

    def arithmetic_1_sempred(self, localctx:Arithmetic_1Context, predIndex:int):
            if predIndex == 2:
                return self.precpred(self._ctx, 3)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 2)
         

    def arithmetic_2_sempred(self, localctx:Arithmetic_2Context, predIndex:int):
            if predIndex == 4:
                return self.precpred(self._ctx, 5)
         

            if predIndex == 5:
                return self.precpred(self._ctx, 4)
         

            if predIndex == 6:
                return self.precpred(self._ctx, 3)
         

            if predIndex == 7:
                return self.precpred(self._ctx, 2)
         

    def string_1_sempred(self, localctx:String_1Context, predIndex:int):
            if predIndex == 8:
                return self.precpred(self._ctx, 2)
         




