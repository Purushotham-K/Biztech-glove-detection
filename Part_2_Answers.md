Q1: Choosing the Right Approach
 Answer: I would use object detection because i nedd to check whether the label is present and also where it is no the product. Since all products look almost the same, detecting the lable area is more reliable the classifying the whole image. Classification may fail if the label is small or partly hidden. Segmentation is not required because we don't need exact label boundaries. If detection does not work well, I would crop the label area and use classification as a fallback. 
 
 Q2: Debudding a Poorly Performing model
 Answer: First, I would compare the training images with factory images to check for changes lighting or camera angle. Then i would visualizw the predictions to see where the model the model making mistakes. I would also verify if the label in the datasets are correct. Next i would test the model on a few factory iamges. Finally, I would retain or fine-tune the model using some real factory data.

 Q3: Accuracy vs Real Risk
 Answer: Accuracy is not the right metric here because even a small number of missed defective products can cause serious issues. I would focus more on recall, especially for the defective class, to reduse missed detections. A confusion matrix would help understand false negatives clearly. In quality control systems, it is better to flag extra products than miss defective ones. Therefore, business risk is more important than overall accuracy.

 Q4: Annotation Edge Cases
 Answer: Blurry or partailly visible objects should be included selectively in the dataset. Keeping some of them helps the model become more robust to real-world conditions like motion blur or occlusion. However too many low-quality annotations can confuse the model and reduce overall performance. The Trade-off is between robustness and noise in the training data. A balanced approach is to include them but label carefully or assign them to a separate validation set.