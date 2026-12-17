hours_studied = [[1], [2], [3], [4], [5]]
exam_scores = [52, 58, 65, 71, 78]

study_hours = [row[0] for row in hours_studied]
mean_hours = sum(study_hours) / len(study_hours)
mean_score = sum(exam_scores) / len(exam_scores)

slope = sum(
    (hours - mean_hours) * (score - mean_score)
    for hours, score in zip(study_hours, exam_scores)
) / sum((hours - mean_hours) ** 2 for hours in study_hours)
intercept = mean_score - slope * mean_hours

predicted_score = slope * 6 + intercept
print(f"Predicted score after 6 hours of study: {predicted_score:.1f}")
