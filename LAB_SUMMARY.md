# AI & Expert Systems Lab Summary
**Course:** CT-361 Artificial Intelligence & Expert Systems  
**Department:** Software Engineering, NED University

---

## Lab 1: Logic Gates Implementation
**Objective:** Implement basic logic gates using Python

**What Was Done:**
- Implemented fundamental logic gates: AND, OR, NOT, XOR
- Extended to NAND, NOR gates
- Built half-adder circuit demonstrating digital logic composition
- Implemented multi-input XOR operations

**Core Methods:**
- **Bitwise Operations (`&`, `|`, `^`):** Used to perform Boolean algebra operations on binary values (0 and 1)
- **Boolean Logic:** Foundation of all digital systems; gates combine to form complex decision-making circuits
- **Composition:** Complex gates (NAND, NOR) built by composing simpler gates (NOT + AND/OR)

**Why These Methods:**
- Bitwise operators provide efficient hardware-level simulation
- Understanding logic gates is fundamental to neural network activation functions and AI reasoning systems
- Forms basis for knowledge representation and rule-based expert systems

---

## Lab 2: Neural Network from Scratch
**Objective:** Build a simple neural network using only NumPy

**What Was Done:**
- Implemented 2-layer neural network with manual weight initialization
- Created forward propagation with ReLU activation
- Implemented backpropagation algorithm for gradient computation
- Built training loop with weight updates
- Visualized weight matrices

**Core Methods:**
- **ReLU Activation (`max(0, z)`):** Introduces non-linearity while being computationally efficient and solving vanishing gradient problem
- **Matrix Multiplication (`np.dot`):** Efficiently computes weighted sums across layers
- **Gradient Descent:** Updates weights in direction that minimizes loss: `W = W - learning_rate * gradient`
- **Backpropagation:** Chain rule application to compute gradients layer-by-layer from output to input

**Why These Methods:**
- ReLU is preferred over sigmoid/tanh because it doesn't saturate for positive values, allowing faster training
- Matrix operations leverage vectorization for computational efficiency
- Backpropagation enables learning by quantifying each weight's contribution to error

---

## Lab 3: Data Preprocessing
**Objective:** Prepare data for neural network training

**What Was Done:**
- Compared StandardScaler (mean=0, std=1) vs MinMaxScaler (range 0-1)
- Handled missing values using imputation strategies
- Applied preprocessing pipeline to Iris dataset
- Performed train-test split

**Core Methods:**
- **StandardScaler:** `z = (x - μ) / σ` - Centers data at 0 with unit variance
- **MinMaxScaler:** `x_scaled = (x - min) / (max - min)` - Scales data to [0,1] range
- **Train-Test Split:** Separates data into training (typically 80%) and testing (20%) sets

**Why These Methods:**
- **Standardization** is crucial when features have different units/scales; prevents large-scale features from dominating gradients
- **Normalization** ensures faster convergence in gradient descent by creating similar-magnitude features
- StandardScaler preferred for normally-distributed data; MinMaxScaler when bounded ranges are needed (e.g., image pixels [0-1])
- Train-test split prevents overfitting and provides unbiased performance evaluation

---

## Lab 4: Forward and Backward Propagation
**Objective:** Deep dive into propagation algorithms

**What Was Done:**
- Derived ReLU gradient mathematically (1 if z>0, else 0)
- Implemented gradient computation with printing for debugging
- Demonstrated single-example backpropagation step-by-step

**Core Methods:**
- **Forward Pass:** `Z = W·X + b`, `A = ReLU(Z)` - propagates input through network
- **Backward Pass:** Computes `∂L/∂W`, `∂L/∂b` using chain rule
- **Gradient Checking:** Validates computed gradients match numerical approximations

**Why These Methods:**
- ReLU derivative is computationally cheap (comparison operation) unlike sigmoid's exponential
- Gradient flow understanding is critical for debugging training issues (vanishing/exploding gradients)
- Step-by-step computation reveals how errors propagate backwards through network layers

---

## Lab 5: Deep Learning with Keras/TensorFlow
**Objective:** Use high-level frameworks for neural network design

**What Was Done:**
- Compared different architectures ([64,32], [256,128,64], [512,256])
- Implemented dropout regularization (0.3 rate) to prevent overfitting
- Trained MNIST classifier with visualization of training curves
- Analyzed accuracy vs architecture depth trade-offs

**Core Methods:**
- **Dropout:** Randomly sets fraction of neurons to 0 during training; prevents co-adaptation
- **Softmax Activation:** `softmax(z_i) = e^(z_i) / Σe^(z_j)` - converts logits to probability distribution
- **Categorical Cross-Entropy Loss:** `-Σy_true·log(y_pred)` - measures prediction quality for multi-class
- **Adam Optimizer:** Adaptive learning rate method combining momentum and RMSProp

**Why These Methods:**
- Dropout acts as ensemble learning; forces network to learn robust features not dependent on specific neurons
- Softmax ensures outputs sum to 1 (valid probability distribution)
- Cross-entropy penalizes confident wrong predictions more than uncertain ones
- Adam adapts learning rates per-parameter, accelerating convergence without manual tuning

---

## Lab 6: Edge Detection
**Objective:** Apply image processing operations for edge detection

**What Was Done:**
- Compared Sobel, Prewitt, and Canny edge detectors on real image (`input.jpg`)
- Tested Canny with different threshold combinations
- Analyzed noise effects (Gaussian vs salt-and-pepper) on edge detection quality

**Core Methods:**
- **Grayscale Conversion:** `Gray = 0.299R + 0.587G + 0.114B` - reduces 3-channel color to 1-channel intensity
- **Gaussian Blur:** `G(x,y) = (1/2πσ²)·e^(-(x²+y²)/2σ²)` - smooths image using weighted averaging
- **Sobel Operator:** Convolves image with horizontal/vertical kernels to find intensity gradients
- **Canny Edge Detection:** Multi-stage algorithm: Gaussian smoothing → gradient computation → non-maximum suppression → hysteresis thresholding

**Why These Methods:**
- **Grayscale:** Edge detection works on intensity changes; color channels add unnecessary complexity and computational cost
- **Gaussian Blur:** Reduces high-frequency noise that causes false edge detections; preserves edges better than box filter due to weighted smoothing
- **Sobel:** Approximates image derivative; edges are locations of rapid intensity change (high gradient magnitude)
- **Canny:** Superior to Sobel/Prewitt because: (1) Gaussian smoothing reduces noise, (2) non-maximum suppression thins edges to single-pixel width, (3) hysteresis uses dual thresholds to preserve connected edges while rejecting noise

**Key Insight:** Preprocessing (grayscale + blur) is essential before edge detection to isolate true edges from noise artifacts.

---

## Lab 7: Real-Time Image Processing
**Objective:** Perform feature extraction and analysis on static images

**What Was Done:**
- Contour detection with area filtering (>500 pixels)
- HSV-based color filtering for red object detection
- ORB keypoint detection and counting
- All operations adapted from webcam to static image processing

**Core Methods:**
- **Gaussian Blur (21x21 kernel):** Larger kernel than Lab 6 for more aggressive noise reduction in contour detection
- **Canny Edge Detection:** Finds edges as input for contour finding
- **Contour Detection (`cv2.findContours`):** Groups connected edge pixels into closed curves
- **HSV Color Space:** `H` (hue: color type), `S` (saturation: color intensity), `V` (value: brightness)
- **ORB (Oriented FAST and Rotated BRIEF):** Fast feature detector combining corner detection with binary descriptors

**Why These Methods:**
- **Larger Gaussian kernel (21x21):** When detecting contours, we want to merge nearby edges and eliminate small noise contours; aggressive smoothing achieves this
- **HSV vs RGB for color filtering:** HSV separates color information (H) from lighting conditions (V), making color detection robust to illumination changes. RGB channels are interdependent.
- **Contour area filtering:** Eliminates noise detections; only objects above threshold are meaningful
- **ORB features:** Rotation-invariant and scale-tolerant; useful for object recognition and tracking

---

## Lab 9: Face/Object Detection
**Objective:** Develop computer vision application using Haar Cascades

**What Was Done:**
- Face, eyes, and smile detection using pre-trained Haar Cascade classifiers
- Face counting with visual annotations
- Face region extraction and saving
- All adapted to static image processing for reproducibility

**Core Methods:**
- **Haar Cascade Classifiers:** Machine learning-based object detection using rectangular features (Viola-Jones algorithm)
- **Histogram Equalization (`cv2.equalizeHist`):** Enhances contrast by spreading out intensity distribution
- **ROI (Region of Interest):** Searches for eyes/smiles only within detected face regions
- **Scale Factor & Min Neighbors:** Control detection sensitivity and false positive rate

**Why These Methods:**
- **Histogram equalization:** Haar cascades trained on normalized contrast images; equalization makes detection robust to varying lighting conditions
- **Cascade structure:** Multiple stages of simple classifiers; rejects non-face regions quickly (computational efficiency), applies complex features only to candidates
- **ROI-based detection:** Eyes/smiles are always within faces; constraining search space reduces false positives and computation
- **Parameter tuning:** `scaleFactor` controls pyramid levels (multi-scale detection); `minNeighbors` requires multiple overlapping detections (reduces false positives)

---

## Lab 10: Knowledge Representation
**Objective:** Represent knowledge using frames and inheritance in expert systems

**What Was Done:**
- Implemented frame-based knowledge system using Python classes
- Created hierarchical taxonomy: Animal → Mammal → Dog
- Added procedural attachments (methods computing speed, energy)
- Implemented multiple inheritance (AmphibiousVehicle from WaterVehicle + LandVehicle)

**Core Methods:**
- **Frame Representation:** Data structure with slots (attributes) and values
- **Inheritance (`super()`):** Child frames inherit parent attributes and behaviors
- **Method Overriding:** Specialized frames can redefine inherited methods
- **Multiple Inheritance:** Frame inherits from multiple parents (MRO - Method Resolution Order)

**Why These Methods:**
- **Frames model real-world taxonomy:** Captures "is-a" relationships efficiently (Dog is-a Mammal is-a Animal)
- **Inheritance reduces redundancy:** Common attributes defined once in parent; all children automatically have them
- **Procedural attachments:** Unlike static databases, frames can contain logic (methods) enabling dynamic reasoning
- **Expert system foundation:** Medical diagnosis systems use frames (Disease → InfectiousDisease → Flu with inherited symptoms and treatments)

---

## Lab 11: Lexical Analysis with Flex
**Objective:** Understand Flex program structure for tokenization

**What Was Done:**
- Built token counter recognizing keywords and identifiers
- Added comment recognition and removal
- Implemented symbol table for identifier tracking
- Used regular expressions for pattern matching

**Core Methods:**
- **Regular Expressions:** Pattern matching language (e.g., `[a-zA-Z][a-zA-Z0-9]*` matches identifiers)
- **Finite Automata:** Flex compiles regex into DFA (Deterministic Finite Automaton) for efficient scanning
- **Token Classification:** Groups characters into meaningful units (keywords, operators, literals)
- **Longest Match Rule:** When multiple patterns match, Flex selects longest match

**Why These Methods:**
- **Lexical analysis is compilation first phase:** Breaks character stream into tokens for parser
- **Regex provides declarative specification:** Concise description of token patterns without procedural code
- **DFA ensures linear-time scanning:** Each character examined exactly once; O(n) complexity
- **Flex automation:** Hand-coding lexer is error-prone; Flex generates optimized C code automatically

---

## Lab 12: Pattern Matching & Chatbots
**Objective:** Use Flex for rule-based pattern matching

**What Was Done:**
- Extended Flex to recognize numbers and date formats (MM/DD/YYYY, YYYY-MM-DD)
- Built weather chatbot responding to queries
- Implemented case-insensitive matching using `(?i)` regex flag
- Demonstrated expert system dialogue processing

**Core Methods:**
- **Pattern-Action Rules:** `pattern { C_code_action }` - when pattern matches, execute action
- **Case-Insensitive Regex (`(?i)`):** Matches regardless of letter case
- **Greedy vs Non-Greedy Matching:** Controls whether regex consumes maximum or minimum characters
- **State-Based Recognition:** Can maintain context across multiple pattern matches

**Why These Methods:**
- **Rule-based AI:** Simple expert systems use IF-THEN rules; Flex provides efficient pattern matching engine
- **Date/number recognition:** Real-world applications need to extract structured data from unstructured text
- **Case insensitivity:** User input is unpredictable; robust systems handle variations
- **Chatbot foundation:** Modern chatbots started with pattern-matching (ELIZA); now enhanced with ML but concept remains

---

## Lab 13: Event-Driven Decision Logic
**Objective:** Implement reactive systems where inputs trigger actions

**What Was Done:**
- Built smart home monitoring system (temperature, motion, door sensors)
- Implemented medical diagnosis with nested conditions (age-based risk assessment)
- Created function-based action system returning structured decisions
- Combined all three approaches in unified demonstration

**Core Methods:**
- **Condition-Action Rules:** `if condition then action` - reactive logic pattern
- **Nested Conditionals:** Complex decision trees with multiple criteria
- **Sensor Fusion:** Combining multiple inputs for context-aware decisions (motion + door → intrusion alert)
- **Function Return Pattern:** Decouples decision logic from action execution

**Why These Methods:**
- **Rule-based expert systems:** Medical diagnosis, industrial control, and home automation use IF-THEN rules for transparency and explainability
- **Nested conditions model domain expertise:** Human experts use hierarchical reasoning (if elderly AND chest_pain → CRITICAL)
- **Sensor fusion mimics human perception:** Context matters; motion alone isn't alarming, but motion + open_door + nighttime → security threat
- **Function returns enable testing:** Separating decision (pure function) from action (side effect) makes logic testable and reusable

---

## Lab 14: ML Application Deployment
**Objective:** Deploy real-time ML application solving practical problem

**What Was Done:**
- Built drowsiness detection system using face/eye detection
- Optimized inference with frame downscaling (0.5x resolution)
- Measured performance (average detection time, FPS estimation)
- Simulated audio feedback for drowsiness alerts
- Provided deployment guide for production scenarios

**Core Methods:**
- **Frame Downscaling:** `cv2.resize(fx=0.5, fy=0.5)` - reduces resolution by 50%
- **Timing Measurement:** `time.time()` before/after detection to measure latency
- **FPS Calculation:** `FPS = 1 / avg_detection_time` - frames processable per second
- **Drowsiness Logic:** Eyes not detected → drowsy state → trigger alert

**Why These Methods:**
- **Downscaling trades accuracy for speed:** Face detection on 640x480 vs 320x240 is ~4x faster (pixel count²); acceptable for coarse detection
- **Real-time constraint:** System must process frames faster than camera captures them (typically 30 FPS = 33ms/frame)
- **Performance profiling identifies bottlenecks:** Measuring detection time reveals if system can run on target hardware (mobile device vs server)
- **Practical deployment considerations:** Alert fatigue, false positives, hardware constraints, and user experience are critical for real-world AI systems

**Deployment Insights:**
- **Edge vs Cloud:** Face detection better on-device (privacy, latency); classification could be cloud-based (model complexity)
- **Model optimization:** TensorFlow Lite, ONNX, quantization reduce model size and inference time for edge deployment
- **Monitoring:** Production systems need logging, error handling, fallback mechanisms

---

## Cross-Lab Themes

### Preprocessing Pipeline
Almost every lab demonstrates preprocessing importance:
1. **Grayscale conversion** - Simplifies data, reduces dimensionality
2. **Normalization/scaling** - Ensures numerical stability in learning
3. **Noise reduction** - Improves signal-to-noise ratio
4. **Feature extraction** - Transforms raw data into meaningful representations

### Why Gaussian Blur + Grayscale is Ubiquitous

**Gaussian Blur:**
- **Noise suppression:** Real-world images contain sensor noise, compression artifacts; blur averages neighboring pixels, reducing noise while preserving edges better than uniform averaging
- **Scale-space representation:** Creates multi-scale image pyramid; features detectable at different resolutions
- **Gradient stability:** Smoothing prevents sudden intensity changes that cause false edge detections
- **Mathematical properties:** Gaussian is separable (1D operations in X then Y = 2D operation, computationally efficient), rotationally symmetric, and theoretically optimal for certain noise models

**Grayscale Conversion:**
- **Computational efficiency:** 1 channel vs 3 channels = 3x faster processing
- **Algorithm design:** Most classical CV algorithms (edges, corners, contours) operate on intensity gradients; color channels are redundant or confusing
- **Perceptual accuracy:** Weighted conversion (0.299R + 0.587G + 0.114B) matches human luminance perception
- **Simplification:** Removes color dependencies; edge at red-green boundary has same intensity gradient regardless of colors

**Combined Effect:**
```
Raw Image → Grayscale → Gaussian Blur → Feature Detection
```
This pipeline is fundamental because:
- Reduces data dimensionality (3 channels → 1)
- Removes noise that causes false detections
- Preserves true edges while smoothing textures
- Matches assumptions of classical algorithms (intensity-based)

### Machine Learning Evolution
Labs progress from:
1. **Symbolic AI** (Logic gates, frames, rules) - Human-encoded knowledge
2. **Classical ML** (Manual feature engineering + learning) - Lab 2-5
3. **Deep Learning** (End-to-end learned features) - Lab 5 with Keras
4. **Practical Deployment** (Real-world constraints) - Lab 14

### Performance vs Accuracy Trade-offs
Multiple labs demonstrate this engineering principle:
- **Lab 5:** Deeper networks (more accuracy) vs training time
- **Lab 6:** Canny (accurate edges) vs Sobel (faster computation)
- **Lab 14:** Frame resolution vs inference speed

---

## Technical Skills Acquired

### Python Libraries Mastery
- **NumPy:** Vectorized operations, matrix algebra, broadcasting
- **Pandas:** Data manipulation, preprocessing pipelines
- **Scikit-learn:** Scalers, train-test split, preprocessing tools
- **TensorFlow/Keras:** Deep learning model construction, training, evaluation
- **OpenCV:** Image I/O, transformations, feature detection, object detection
- **Matplotlib:** Visualization, training curves, weight matrices

### Computer Vision Concepts
- **Image representations:** Grayscale, RGB, HSV color spaces
- **Filtering:** Gaussian blur, Sobel operators, convolution kernels
- **Edge detection:** Gradient-based (Sobel, Prewitt) vs optimal (Canny)
- **Feature detection:** Contours, ORB keypoints, Haar cascades
- **Object detection:** Cascade classifiers, ROI-based search

### AI & Expert Systems
- **Knowledge representation:** Frames, inheritance, taxonomies
- **Rule-based reasoning:** Condition-action rules, forward chaining
- **Pattern matching:** Regular expressions, lexical analysis
- **Neural networks:** Activation functions, backpropagation, loss functions
- **Model deployment:** Optimization strategies, performance profiling

### Software Engineering Practices
- **Modular design:** Functions, classes, reusable components
- **Code organization:** Separate concerns (data loading, processing, visualization)
- **Performance optimization:** Vectorization, resolution scaling, algorithm selection
- **Documentation:** Code comments, output interpretation, deployment guides

---

## Conclusion

These labs provide comprehensive coverage from AI fundamentals (logic gates, neural networks) through practical applications (face detection, expert systems) to deployment considerations. The consistent use of preprocessing techniques (especially grayscale + Gaussian blur) demonstrates established best practices in computer vision. The progression shows how classical symbolic AI (rules, frames) complements modern machine learning approaches, both essential for building intelligent systems.

**Key Takeaway:** Successful AI applications require understanding both algorithms (what) and methodology (why) - knowing when to use Gaussian blur, why ReLU activates better than sigmoid, and how to trade accuracy for speed in deployment scenarios.
