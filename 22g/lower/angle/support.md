# Opposite-pair support on alternating poses

The [pair-balanced proof](balanced.md) uses only the nonintersection information contained in the angular theorem. Here the two selected creases on **each side** of the line are also constrained directly. All formulas below concern four actual alternating creases of an annular strip of width one. The real lifted inclinations \(x_1,\ldots,x_4\) are relative to the normal to the separating line. The two pairs are numbered \((1,3)\) and \((2,4)\). Write
\[
  c_i=\cos x_i,\quad a_i=|c_i|,\quad s_i=\sin x_i,\quad
  r_i=|Q_i|=\sqrt{1+p_i^2}.
\]
Use tangential and normal coordinates in which the gate vector has components \((r_i s_i,r_i c_i)\). Its center has coordinates \((X_i,\sigma_i D_i)\) with
\[
             \sigma_i\in\{-1,1\},\qquad
       D_i=a_i r_i/2+b_i,\qquad b_i\ge0 .
\]
Signs alternate. No condition is placed on projected intersections of non-crease rulings. Assume for the angle-sum estimates that \(|x_i|+|x_j|<\pi\) whenever i and j are adjacent.

## 1. One common weight on the two material rims

Let i be in the first pair, j in the second pair. For \(-1<\rho<1\) put
\[
 m_{ij}=(x_i+x_j)/2,\quad h_{ij}=(x_i-x_j)/2,\quad
 G_\rho(i,j)=\left[\cos(m_{ij}-\arctan(\rho\tan h_{ij}))\right]_+.
\]
Then
\[
                    L\ \ge\sum_{ij}G_\rho(i,j),              \tag{1}
\]
where the sum has four terms, one for each adjacent pair.

First take \(\rho\ge0\). Give weight \(1+\rho\) to the **single material rim** whose ends on gates j in the second pair are farther out when \(c_j>0\), and \(1-\rho\) to the other rim. The former choice is fixed by the common sign \(\sigma_j\), whether or not the two actual j ends have positive cosines. Repeat the [weighted bound (6)](balanced.md) using signed \(m=m_{ij},h=h_{ij},\gamma=\arctan(\rho\tan h)\). Use signed tangential differences of matched rim displacements, or their variations with weight \(|k|\), to permit either sign of \(k=(1+\rho)\sin(h-\gamma)\). The normal coefficients are
\[
               P=(1+\rho)\cos(h-\gamma)\ge0,\qquad
               |R|=(1-\rho)|\cos(h+\gamma)|.
\]
The normal contribution is at least \(P r_j c_j+R r_i c_i\). Indeed a negative \(c_j\) only weakens its contribution. A positive \(c_i\) is served by the lighter rim, a negative \(c_i\) by the heavier rim whose coefficient is \(P\ge |R|\). Thus the weighted total on this arc dominates
\[
            \cos(m-\gamma)((1+\rho)r_j+(1-\rho)r_i).
\]
It also dominates zero. The four weighted lengths sum to \(2L\) since each material rim has length L. This proves (1). Interchanging i and j proves the negative-\(\rho\) case.

## 2. Separation of opposite marks

For an opposite pair \(i,k\) write
\[
 C=\max(a_i,a_k),\quad s=\max(|s_i|,|s_k|),\quad
 R_{ik}=\frac{|\sin(x_i-x_k)|-s|a_i-a_k|}{2C},\quad
 \tau_{ik}=s/C .
\]
Use this inequality only for \(C>0\). Then
\[
 |X_k-X_i|\ \ge\ R_{ik}-\tau_{ik}(b_i+b_k)
             -\tfrac12\sum_{j=i,k} q_j (r_j-1),
 \qquad q_j=\min\{|s_j|,\tau_{ik}a_j\}.                    \tag{2}
\]
The simpler choice \(q_j=\tau_{ik}a_j\) also works.

For each of the two gates take a unit subsegment, either centered or adjacent to its end nearer the line. The centered version has the same center coordinates. The offset version changes its center tangentially by at most \(|s_j|(r_j-1)/2\) and has normal depth \(a_j/2+b_j\). Denote the two new centers by \(X'_j,D'_j\). Since the unit segments do not cross transversely in both relative interiors, some supporting line through one of them puts both ends of the other in the same closed half-plane. For parallel lines the following inequality is trivial. In all cases
\[
       C|X'_k-X'_i|+s|D'_k-D'_i|\ \ge\ |\sin(x_i-x_k)|/2 .
\]
Here the absolute vertical displacement is a difference of depths because the two selected gates are on the same side. A centered subsegment is charged at most \(a_j(r_j-1)/2\) on this difference in addition to the depth difference from \(a_j/2+b_j\). Choose independently the cheaper of the two options and rearrange to get (2).
