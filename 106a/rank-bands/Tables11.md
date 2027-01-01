# Integer witnesses for the 11/100 proof

Each line specifies one fixed recurrence with at most 22 steps. All units are M=100000. The initial Y is M. A row gives the successive upper bounds Y′ for the density times M, with upward rounding at each step. Verification uses only products and comparisons of integers.

For the ordinary WD mixing estimate take C=0. For a corrected estimate let A₀ be the specified integer lower bound on Ma and set C=max(0,2A₀−Y). For the indicated integer lower argument f, put
$$
 u=\max(0,\min(2f,2Y+f-M)),\qquad
 v=\max(0,\min(2f,Y+f-M/2)).
$$
The following are lower bounds for the loss times M, with the maximum taken over the allowed choices.
$$
 d_1=\frac{u(4Y+2f-2M-u)}{4(Y-C)},\qquad
 d_2=\frac{v(2Y+2f-M-v)}{4(M/2-C)},\qquad
 d_3=\frac{(3A_0-M)f^2}{M(M-2C)}.
$$
The first is the internal bound and the second is the half-size mixing bound in [Half.md](Half.md). The last is [Singleton.md](Singleton.md) and is optional. A transition with additive allowance e is certified by
$$
                   Y+e-Y'\le\max d_j .
$$
Thus one can multiply by the positive denominator of just one successful choice. The step after subtracting any of these bounds is nondecreasing in Y. For d₃ this holds since its denominator increases, and the other two are checked in [Half.md](Half.md). When a corrected row has A₀=33333 the actual a>1/3 justifies use of d₂, and the smaller A₀ is used only for the singleton count. No half-size input is used in the zero-excess rank rows.

## Ordinary initial iterations

Here use d₁ only with C=e=0. Each f is constant. Rows for f=8500,11300,13500 also appear in [Arithmetic.md](Arithmetic.md).

~~~text
f       successive Y
3000    97000 94093 91282 88569 85957 83448 81044 78746 76556 74475 72504 70642 68889 67244 65706 64272 62940 61707
5200    94800 89886 85272 80971 76994 73348 70038 67063 64417
7800    92200 85060 78630 72950 68043
8500    91500 83790 76935 70984
8200    91800 84333 77657
11300   88700 78840 70573 63985 59046 55584 53314 51807 50734 49931 49308
13500   86500 75107 66082 59512 55197 52612 50947 49785
~~~

## Low-defect image constructions

For r>0 use A₀=33333, d₁ and d₂, e=0.

~~~text
f       successive Y
6300    93700 87824 82398 77444 72979 69012 65541 62502 59802 57469 55520 53953 52746 51851 51176 50652 50235 49897
8200    91800 84333 77657 71817 66835 62705 59159 56251 54015 52423 51309 50496 49881
10400   89600 80408 72543 66080 60974 56846 53818 51834 50497 49552
~~~

For r=0 use d₁ only, corrected by the listed A₀, with e=0.

~~~text
A₀    f      successive Y
32670 7100   92900 86343 80367 75002 70269 66174 62704 59701 57153 55079 53470 52286 51418 50760 50247 49837 49503 49227 48995 48797 48627 48479
32900 9100   90900 82712 75515 69366 64285 60144 56756 54179 52389 51154 50263 49596 49082 48675 48346 48075 47848 47656
32900 10400  89600 80408 72543 66080 61019 56944 53941 51956 50613 49660 48956 48419 47998 47660
32900 11800  88200 77979 69512 62888 57817 54116 51752 50200 49125 48347 47764 47313
~~~

## Additive degree checks

Here C=0 always. Use d₁ and d₂ on the first row, d₁ alone on the other two. These iterations are for the degree argument only, so e represents the assumed small degree, not a change of word budget.

~~~text
f      e      successive Y
34900  1300   66400 50444 45397 42108 39761 38021 36695 35664 34850 34200 33676 33251
40900   235   59335 44619 39765 37376 35973 35062 34431 33975 33634 33374 33171 33011 32884 32781 32698 32630 32575
41900   400   58500 44075 39354 37057 35727 34880 34306 33901 33607 33390 33226 33102 33006 32932 32875
~~~

## High-defect corrected iteration

Use d₁,d₂,d₃ and e=0. A₀ is justified by the r₀ table in [High11.md](High11.md). For each word-cost parameter c in a given interval [d,e′], the jth lower argument fⱼ/M is at most both endpoint values of 2P(c)−(j+2)c², a concave function of c. The interval endpoints and affine P are in the last four rows of the lower-bound table there.

~~~text
[.04,.055] A₀=35000
f   14900 14700 14600 14400 14200 14100 13800 13500 13200 12900 12600 12300
Y   85100 72974 63782 56887 52418 49845 48286 47059 46087 45313 44695 44200

[.055,.07] A₀=36333
f   15800 15500 15200 14900 14500 14000 13500 13100 12600 12100
Y   84200 71609 62298 55241 51116 48889 47426 46308 45469 44841

[.07,.077] A₀=37666
f   16500 16000 15500 15000 14400 13800 13200 12600 12000 11400
Y   83500 70662 60956 53900 50106 48134 46726 45710 44981 44463

[.077,.083] A₀=38333
f   16800 16200 15600 15000 14300 13600 12900 12300
Y   83200 70272 60371 53313 49659 47748 46404 45445
~~~

For instance in the last transition, Y=46404 and C=30262. Here v=8704, so d₂=8704²/(4·19738)>959. This suffices for Y′=45445. The endpoint bound needed in the proof is only 45500.
