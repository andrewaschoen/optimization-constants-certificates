# Integer arithmetic for the nine short recurrences

WD v2 (8) uses
$$
 P_1(y,F)=\max_{0\le p\le\min(y,F)}
                 p(2y+F-1-p)/y .
$$
For every F used here 0≤F≤1. The maximizing p is the positive part of (2y+F−1)/2 clipped at F. The map y↦y−P₁(y,F) is nondecreasing for y>0, as shown in WD §8.2, and is nonincreasing in F. These properties persist upon adding a constant.

A hand certificate for y↦y−P₁(y,F)+η starts at Y=100000. Use integer units M=100000, f=MF, e=Mη. At each step let
$$
 p_2=\max(0,\min(2f,2Y+f-M)),\qquad N=p_2(4Y+2f-2M-p_2).
$$
The next Y is Y+e−⌊N/(4Y)⌋, an upward bound. Equivalently, to verify the transition Y→Y′ one need only multiply integers to check 4Y(Y+e−Y′)≤N. All rows start afresh at M. The entries after the bar give successive Y′, each divided by M in the proof.

~~~text
    f   e | iterates
 4600   0 | 95400 91022 86876 82971 79316 75916 72776 69897 67279 64917 62803
 9200   0 | 90800 82533 75281 69102 64016 59988 56925 54687 53111 51992 51157 50510 49994 49572 49221 48925
42500 450 | 57950 43687 39030 36773 35473 34649 34095 33708 33429 33225 33073 32958
 7000   0 | 93000 86527 80617 75301 70598 66514 63039
 8500   0 | 91500 83790 76935 70984
 9800   0 | 90200 81465 73895
11300   0 | 88700 78840 70573 63985 59046 55584 53314 51807 50734 49931 49308 48810 48403
13500   0 | 86500 75107 66082 59512 55197 52612 50947 49785
14000   0 | 86000 74280 65128 58625 54506 52078 50496 49384
~~~

For example the first step of the third row is 100000−42500+450=57950. The last step on that row starts at 33073. Here p₂=8646, N=8646², and 4·33073·565≤8646², giving Y′≤32958<33000. For the last row, starting at 50496 gives p₂=14992 and 4·50496·1112≤14992², sufficient for the strict bound Y′<49400.

No enumeration of automata, interval search or batch run is used.
