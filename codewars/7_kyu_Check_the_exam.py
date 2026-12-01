"""
7 kyu Check the exam
https://www.codewars.com/kata/5a3dd29055519e23ec000074/python

Description:

The first input array is the key to the correct answers to an exam, like ["a", "a", "b", "d"].
The second one contains a student's submitted answers.

The two arrays are not empty and are the same length. Return the score for this array of answers,
giving +4 for each correct answer, -1 for each incorrect answer, and +0 for each blank answer,
represented as an empty string (in C the space character is used).

If the score < 0, return 0.

For example:

    Correct answer     |   Student's answer  |   Result
 ----------------------|---------------------|-----------
 ["a", "a", "b", "b"]  | ["a", "c", "b", "d"]|     6
 ["a", "a", "c", "b"]  | ["a", "a", "b", "" ]|     7
 ["a", "a", "b", "c"]  | ["a", "a", "b", "c"]|     16
 ["b", "c", "b", "a"]  | ["" , "a", "a", "c"]|     0

Fundamentals
Arrays
"""

# 1. enumerate() + index into the student answers, max() to clamp the score at 0
def check_exam(arr1, arr2):
    score = 0
    for i, v in enumerate(arr1):
        if v == arr2[i]:
            score += 4
        elif arr2[i] == "":
            pass
        else:
            score -= 1

    return max(score, 0)


# 2. zip() walks both lists in parallel, blank answers are skipped by the elif
def check_exam(arr1, arr2):
    score = 0
    for correct, student in zip(arr1, arr2):
        if correct == student:
            score += 4
        elif student != "":
            score -= 1
    return max(score, 0)
