## Parabola - JEE Mains(22/6/25) Q7

Let the parabola $y = x^2 + px - 3$ meet the coordinate axes at the points $P$, $Q$, and $R$.

If a circle $C$ with centre at $(-1,-1)$ passes through the points $P$, $Q$, and $R$.

Find the area of the $\triangle PQR$.

**Options**

1. 7  
2. 4  
3. 6  
4. 5

---

## Solution Outline
For a geometric visualization and numerical calculations, see the [`parabola.py`](parabola.py) Python file.

### 1. Intercepts of the Parabola

- The **y-intercept** is obtained by setting $x = 0$:
  $$
  R = (0, -3)
  $$

- The **x-intercepts** $P$ and $Q$ are obtained by setting $y = 0$:
  $$
  x^2 + px - 3 = 0
  $$
  Let the roots be $x = \alpha$ and $x = \beta$, so
  $$
  P = (\alpha, 0), \quad Q = (\beta, 0)
  $$

---

### 2. Circle Condition

The circle has centre $(-1,-1)$.  
Since $P$, $Q$, and $R$ lie on the circle, their distances from the centre are equal.

Using point $R = (0,-3)$, the radius satisfies:
$$
r^2 = (0+1)^2 + (-3+1)^2 = 1 + 4 = 5
$$

Hence, for any point $(x,y)$ on the circle:
$$
(x+1)^2 + (y+1)^2 = 5
$$

---

### 3. Applying the Circle Condition to the x-Intercepts

For points $P$ and $Q$, we have $y = 0$. Substituting:
$$
(x+1)^2 + 1 = 5
$$
$$
(x+1)^2 = 4
$$

Thus:
$$
\alpha = -3, \quad \beta = 1
$$

---

### 4. Determination of $p$

Since $\alpha$ and $\beta$ are the roots of  
$$
x^2 + px - 3 = 0
$$

their sum is:
$$
\alpha + \beta = -p
$$

$$
-3 + 1 = -p \Rightarrow p = 2
$$

---

### 5. Coordinates of the Triangle
Plotted in `parabola.py`
$$
P = (-3, 0), \quad Q = (1, 0), \quad R = (0, -3)
$$

These points are also used in the accompanying Python file for plotting and verification.

---

### 6. Area of $\triangle PQR$

The base $PQ$ lies on the x-axis and has length:
$$
|1 - (-3)| = 4
$$

The height is the vertical distance of $R$ from the x-axis:
$$
|-3| = 3
$$

$$
\therefore \text{Area} = \frac{1}{2} \times 4 \times 3 = 6
$$

---

## Final Answer

$$
\boxed{Area = 6}
$$

(Option 3)