# Chapter 1: Vectors
* **Physics Perspective:** Arrows pointing in space with a length and direction

* **Computer Science Perspective:** Ordered list of numbers such as $
A = \begin{pmatrix} 1 \\ 3 \end{pmatrix}$

* **Mathematician Perspective:** A vector can be anything where theres a sensible notion of adding 2 vectors OR multiplying a vector with a number.

* In linear algebra, typically the vectors are rooted at the origin.
* Adding vectors is done by adding each elemnt with one another. For example: $
\begin{pmatrix} 1 \\ 3 \end{pmatrix} + \begin{pmatrix} 4 \\ -1 \end{pmatrix} = \begin{pmatrix} 5 \\ 2 \end{pmatrix}$
* When multiplying a vector by a number, this is referred to as scaling. The number that is used for scaling is called a scalar.

# Chapter 2: Linear Combinations, Span, & Basis Vectors
* Basis Vectors: $\hat{\imath} = \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \hat{\jmath} = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$
    * These are the base of the coordinate system. We can choose other basis vectors and get a completely representable coordinate system. But with these 2 basis vectors we can create a linear combination that represents any other vector in the system as long as the two  vectors aren't on the same line or both arent the 0 vector.
* $ A = \begin{pmatrix} 1 \\ 3 \end{pmatrix} = 1*\hat{\imath} + 3*\hat{\jmath}$

* The **span** of vectors v and w is the set of all linear combinations: a\*v+b\*w
* If a vector u is in the span of v and w, then it is linearly dependent. In other words, u = a\*v+b\*w. Otherwise its linearly independent

# Chapter 3: Linear Transformations and Matrices
