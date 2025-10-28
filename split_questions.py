#!/usr/bin/env python3
"""
Script to split a string of questions into a list of individual questions.
"""


def split_questions(questions_string):
    """
    Split a string containing multiple questions into a list of individual questions.
    
    Args:
        questions_string (str): A string containing one or more questions
        
    Returns:
        list: A list of individual questions
    """
    # Split by question mark and filter out empty strings
    questions_list = [
        q.strip() + "?" 
        for q in questions_string.split("?") 
        if q.strip()
    ]
    
    return questions_list


def main():
    # Example usage with a string of questions
    questions_string = "What is your name? How old are you? Where do you live? What do you like to do?"
    
    # Initialize the list by splitting the questions
    questions_list = split_questions(questions_string)
    
    # Display the results
    print("Original string:")
    print(questions_string)
    print("\nSplit into list:")
    for i, question in enumerate(questions_list, 1):
        print(f"{i}. {question}")
    
    print("\nList representation:")
    print(questions_list)


if __name__ == "__main__":
    main()
