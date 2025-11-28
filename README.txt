AI LAB EXERCISES - PROJECT STRUCTURE
================================================================================

This directory contains solutions for all exercises from Labs 1-14 of the 
AI & Expert Systems course.

DIRECTORY STRUCTURE:
├── lab1/               (Logic Gates)
├── lab2/               (Neural Networks from Scratch)
├── lab3/               (Data Preprocessing)
├── lab4/               (Forward & Backward Propagation)
├── lab5/               (TensorFlow/Keras)
├── lab6/               (Image Processing - OpenCV)
├── lab7/               (Real-Time Computer Vision)
├── lab9/               (Face/Object Detection)
├── lab10/              (Frame-Based Knowledge)
├── lab11/              (Flex Lexical Analysis)
├── lab12/              (Pattern Matching)
├── lab13/              (Decision Logic)
├── lab14/              (Real-Time ML Deployment)
├── EXECUTION_GUIDE.txt (Complete execution instructions)
├── manual.txt          (Original lab manual)
└── README.txt          (This file)

QUICK START:
1. Install dependencies: 
   - Python: pip3 install numpy pandas scikit-learn tensorflow opencv-python matplotlib
   - C/Flex (Labs 11-12): sudo apt install flex gcc (Linux) or brew install flex (Mac)
2. Compile Flex programs: ./compile_flex.sh
3. Navigate to any lab folder: cd lab1
4. Run Python exercises: python3 exercise1_nand_nor.py
5. Run Flex exercises: cd lab11 && ./exercise1_count_tokens < sample_input.txt
6. See EXECUTION_GUIDE.txt for detailed instructions

LAB OVERVIEW:

LAB 1 - Logic Gates (Python)
    - exercise1_nand_nor.py: NAND and NOR gate implementations
    - exercise2_half_adder.py: Half adder using XOR and AND
    - exercise3_multi_xor.py: Multi-input XOR for odd parity

LAB 2 - Neural Networks from Scratch (NumPy)
    - exercise1_relu_network.py: Network with ReLU activation
    - exercise2_layer_computation.py: Layer-by-layer output computation
    - exercise3_weight_visualization.py: Weight effect visualization

LAB 3 - Data Preprocessing (scikit-learn)
    - exercise1_scaler_comparison.py: StandardScaler vs MinMaxScaler
    - exercise2_missing_values.py: Missing value imputation
    - exercise3_iris_preprocessing.py: Real-world dataset preprocessing

LAB 4 - Backpropagation (NumPy)
    - exercise1_relu_gradient.py: ReLU gradient derivation
    - exercise2_gradient_printing.py: Print gradients at each layer
    - exercise3_single_example_backprop.py: Single example training

LAB 5 - TensorFlow Neural Networks (TensorFlow/Keras)
    - exercise1_architectures.py: Experiment with different architectures
    - exercise2_dropout.py: Dropout for overfitting prevention
    - exercise3_training_plot.py: Training/validation curves visualization

LAB 6 - Image Processing (OpenCV)
    - exercise1_edge_comparison.py: Sobel vs Prewitt vs Canny
    - exercise2_canny_thresholds.py: Threshold adjustment effects
    - exercise3_noise_effect.py: Noise impact on edge detection

LAB 7 - Real-Time Computer Vision (OpenCV + Webcam)
    - exercise1_contour_detection.py: Detect contours on moving objects
    - exercise2_color_filtering.py: HSV-based red object detection
    - exercise3_feature_counting.py: Count features per frame

LAB 9 - Face/Object Detection (OpenCV + Webcam)
    - exercise1_eyes_smile_detection.py: Detect faces, eyes, and smiles
    - exercise2_count_faces.py: Count faces in each frame
    - exercise3_save_faces.py: Save detected face regions

LAB 10 - Frame-Based Knowledge Representation (Python)
    - exercise1_animal_frames.py: Animal hierarchy with inheritance
    - exercise2_procedural_attachments.py: Speed computation methods
    - exercise3_multiple_inheritance.py: Amphibious vehicle example

LAB 11 - Flex Lexical Analysis (C/Flex)
    - exercise1_count_tokens.l: Count identifiers and keywords
    - exercise2_comment_support.l: Detect and handle comments
    - exercise3_symbol_table.l: Generate symbol table

LAB 12 - Pattern Matching (C/Flex)
    - exercise1_numbers_dates.l: Pattern recognition for numbers and dates
    - exercise2_weather_chatbot.l: Rule-based weather chatbot
    - exercise3_case_insensitive.l: Case-insensitive matching

LAB 13 - Decision Logic Systems (Python)
    - exercise1_medical_diagnosis.py: Symptom-based diagnosis
    - exercise2_nested_conditions.py: Advanced diagnosis with risk levels
    - exercise3_function_actions.py: Smart home control system

LAB 14 - Real-Time ML Deployment (OpenCV + Webcam)
    - exercise1_optimized_inference.py: Performance-optimized detection
    - exercise2_audio_feedback.py: Detection with audio alerts
    - exercise3_deployment_guide.py: Deployment instructions

IMPORTANT NOTES:
- All solutions are simple and clean (no comments as requested)
- Labs 6-7, 9, 14 exercises require a working webcam
- Labs 6-7, 9 exercises may generate output images in their folders
- Labs 11-12 are implemented in C/Flex (not Python)
- Use ./compile_flex.sh to build Lab 11-12 executables
- Press ESC to exit webcam-based programs
- See EXECUTION_GUIDE.txt for complete execution instructions

UTILITY SCRIPTS:
- compile_flex.sh: Compiles all Flex (.l) files into executables
- invert_colors.sh: Inverts colors of PNG images using 'convert'
- generate_screenshots.sh: Generates screenshots using 'termshot' and 'magick'

FOR REPORT GENERATION:
Refer to EXECUTION_GUIDE.txt for:
- How to run each exercise
- How to capture console output
- How to save screenshots from webcam programs
- How to include generated visualizations

================================================================================
