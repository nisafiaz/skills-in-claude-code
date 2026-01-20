"""
MCQ Generator Script
Generates analytical and logical MCQs for professional-level topics
"""

import random
import json
from typing import List, Dict, Any

class MCQGenerator:
    def __init__(self):
        self.question_templates = {
            "application": [
                "In the scenario where {scenario}, which of the following approaches would be most appropriate?",
                "Given the situation {situation}, what would be the best course of action?",
                "When faced with {challenge}, which method would yield the most effective results?"
            ],
            "analysis": [
                "What is the most likely explanation for {phenomenon}?",
                "Which factor is primarily responsible for {outcome}?",
                "What pattern can be observed in {data_set}?"
            ],
            "evaluation": [
                "Which of the following approaches is most suitable for {context}?",
                "What would be the most significant limitation of {method}?",
                "Which consideration is most critical when implementing {solution}?"
            ],
            "synthesis": [
                "How would you integrate {concept1} and {concept2} to address {problem}?",
                "What would be the combined effect of {factor1} and {factor2} on {outcome}?",
                "How would you reconcile {approach1} with {approach2} in {context}?"
            ]
        }

        self.explanation_templates = {
            "correct": [
                "Option {letter} is correct because {reasoning}. This relates to {principle} which states that {principle_detail}. For example, {example}. This concept is important because {significance}.",
                "The correct answer is {letter} as it {reasoning}. This aligns with {framework} which emphasizes {key_point}. This demonstrates {important_concept}.",
                "{letter} is the correct answer because {detailed_reasoning}. This connects to {related_concept} and illustrates {key_principle}."
            ],
            "incorrect": [
                "Option {letter} is incorrect because {error_reasoning}. This option might seem plausible because {plausibility_reason}, but {correction}. The error in reasoning here is {error_type}. Instead, {correct_approach}.",
                "{letter} is incorrect as it {error_description}. This represents a common misconception about {concept_misunderstood}. The accurate information is {correction}.",
                "While {letter} may appear correct, it is actually wrong because {reason_for_error}. The correct understanding is {accurate_information}."
            ]
        }

    def generate_questions(self, topic: str, num_questions: int = 100) -> List[Dict[str, Any]]:
        """Generate a set of MCQs for the given topic"""
        questions = []

        # Distribute question types
        q_types = ["application", "analysis", "evaluation", "synthesis"]
        type_counts = self._distribute_questions(num_questions, len(q_types))

        for i in range(num_questions):
            q_type = q_types[i % len(q_types)]
            question_data = self._generate_single_question(topic, q_type)
            question_data['question_number'] = i + 1
            questions.append(question_data)

        return questions

    def _distribute_questions(self, total: int, num_types: int) -> List[int]:
        """Distribute questions among different types"""
        base_count = total // num_types
        remainder = total % num_types

        counts = [base_count] * num_types
        for i in range(remainder):
            counts[i] += 1

        return counts

    def _generate_single_question(self, topic: str, q_type: str) -> Dict[str, Any]:
        """Generate a single question with answers and explanations"""
        # Generate question stem
        template = random.choice(self.question_templates[q_type])
        question_stem = self._fill_template(template, topic)

        # Generate answer choices
        correct_answer_idx = random.randint(0, 3)
        answers = []

        for i in range(4):
            if i == correct_answer_idx:
                answer_text = self._generate_correct_answer(topic, q_type)
                answers.append({
                    'letter': chr(65 + i),
                    'text': answer_text,
                    'correct': True
                })
            else:
                answer_text = self._generate_distractor(topic, q_type, i)
                answers.append({
                    'letter': chr(65 + i),
                    'text': answer_text,
                    'correct': False
                })

        # Shuffle answers to avoid predictable patterns
        random.shuffle(answers)

        # Generate explanations
        correct_letter = None
        for ans in answers:
            if ans['correct']:
                correct_letter = ans['letter']
                break

        correct_explanation = self._generate_explanation(
            topic, q_type, "correct", correct_letter
        )

        incorrect_explanations = {}
        for ans in answers:
            if not ans['correct']:
                incorrect_explanations[ans['letter']] = self._generate_explanation(
                    topic, q_type, "incorrect", ans['letter']
                )

        return {
            'question': question_stem,
            'answers': answers,
            'correct_answer': correct_letter,
            'explanation': {
                'correct': correct_explanation,
                'incorrect': incorrect_explanations
            },
            'difficulty': self._assign_difficulty(q_type)
        }

    def _fill_template(self, template: str, topic: str) -> str:
        """Fill in placeholders in question templates"""
        # This is a simplified version - in practice, this would be more sophisticated
        # and use actual domain knowledge
        placeholders = {
            'scenario': f"a typical {topic} situation",
            'situation': f"the {topic} context",
            'challenge': f"the {topic} challenge",
            'phenomenon': f"the {topic}-related phenomenon",
            'outcome': f"the {topic} outcome",
            'data_set': f"the {topic} dataset",
            'context': f"the {topic} context",
            'method': f"the {topic} method",
            'problem': f"the {topic} problem",
            'concept1': f"the first {topic} concept",
            'concept2': f"the second {topic} concept",
            'factor1': f"the first {topic} factor",
            'factor2': f"the second {topic} factor",
        }

        filled_template = template
        for placeholder, value in placeholders.items():
            filled_template = filled_template.replace('{' + placeholder + '}', value)

        return filled_template

    def _generate_correct_answer(self, topic: str, q_type: str) -> str:
        """Generate a correct answer for the question"""
        # This would normally use domain-specific knowledge
        # For now, we'll generate generic but plausible answers
        prefixes = [
            f"The appropriate {topic} approach",
            f"The correct {topic} method",
            f"The recommended {topic} solution",
            f"The best {topic} practice",
            f"The effective {topic} strategy"
        ]
        return f"{random.choice(prefixes)} for this situation."

    def _generate_distractor(self, topic: str, q_type: str, idx: int) -> str:
        """Generate a plausible but incorrect answer"""
        prefixes = [
            f"A common {topic} misconception",
            f"An outdated {topic} approach",
            f"A superficial {topic} method",
            f"An incomplete {topic} solution",
            f"A narrow {topic} perspective"
        ]
        return f"{random.choice(prefixes)} that might seem valid."

    def _generate_explanation(self, topic: str, q_type: str, exp_type: str, letter: str) -> str:
        """Generate an explanation for an answer"""
        template = random.choice(self.explanation_templates[exp_type])

        # Fill in template with dynamic content
        reasoning = f"in the context of {topic}, this approach is most aligned with established principles"
        principle = f"the fundamental {topic} principle"
        principle_detail = f"which emphasizes the importance of proper methodology"
        example = f"as demonstrated in standard {topic} applications"
        significance = f"for achieving optimal results in {topic} scenarios"

        filled_explanation = template.format(
            letter=letter,
            reasoning=reasoning,
            principle=principle,
            principle_detail=principle_detail,
            example=example,
            significance=significance,
            error_reasoning=f"it fails to account for key {topic} factors",
            plausibility_reason=f"it addresses part of the {topic} requirement",
            correction=f"proper {topic} methodology requires a more comprehensive approach",
            error_type=f"partial understanding of {topic} complexities",
            correct_approach=f"considering all relevant {topic} variables",
            error_description=f"it overlooks critical {topic} considerations",
            concept_misunderstood=f"the core {topic} concept",
            accurate_information=f"comprehensive {topic} knowledge requires understanding all variables",
            reason_for_error=f"it's based on incomplete {topic} information",
            accurate_information=f"complete {topic} analysis requires holistic consideration"
        )

        return filled_explanation

    def _assign_difficulty(self, q_type: str) -> str:
        """Assign difficulty level based on question type"""
        difficulty_mapping = {
            "application": "Intermediate",
            "analysis": "Intermediate",
            "evaluation": "Advanced",
            "synthesis": "Advanced"
        }
        return difficulty_mapping.get(q_type, "Intermediate")

    def generate_topic_summary(self, topic: str) -> str:
        """Generate a summary for the topic"""
        summary_parts = [
            f"## {topic} Topic Summary\n",
            "### Core Concepts\n",
            "- Fundamental principles of " + topic + "\n",
            "- Key theoretical frameworks\n",
            "- Essential definitions and terminology\n",
            "- Critical relationships between concepts\n\n",

            "### Major Applications\n",
            "- Primary use cases in professional settings\n",
            "- Common implementation strategies\n",
            "- Industry best practices\n\n",

            "### Common Challenges\n",
            "- Typical pitfalls and misconceptions\n",
            "- Complex integration requirements\n",
            "- Emerging trends and developments\n\n",

            "### Professional Considerations\n",
            "- Ethical implications\n",
            "- Regulatory requirements\n",
            "- Quality assurance measures\n"
        ]

        return "".join(summary_parts)

    def generate_study_tips(self, topic: str) -> str:
        """Generate study tips for the topic"""
        tips_parts = [
            f"## Study Tips for {topic}\n",
            "### Preparation Strategy\n",
            "- Begin with foundational concepts before advancing to complex applications\n",
            "- Create concept maps to visualize relationships between ideas\n",
            "- Practice with real-world scenarios and case studies\n\n",

            "### Active Learning Approaches\n",
            "- Use spaced repetition for key definitions and principles\n",
            "- Apply concepts to different contexts to test understanding\n",
            "- Form study groups to discuss complex topics\n\n",

            "### Assessment Preparation\n",
            "- Practice analytical questions that require multi-step reasoning\n",
            "- Focus on understanding rather than memorization\n",
            "- Review both correct and incorrect answers to learn from mistakes\n\n",

            "### Professional Application\n",
            "- Connect theoretical concepts to practical scenarios\n",
            "- Understand the ethical implications of decisions\n",
            "- Stay current with industry developments\n"
        ]

        return "".join(tips_parts)


def main():
    generator = MCQGenerator()

    print("Professional Exam MCQ Generator")
    print("="*40)

    topic = input("Enter the topic for MCQ generation: ")
    num_questions = input("Enter number of questions (default 100): ")

    try:
        num_questions = int(num_questions) if num_questions.strip() else 100
    except ValueError:
        num_questions = 100

    print(f"\nGenerating {num_questions} analytical MCQs for topic: {topic}")

    questions = generator.generate_questions(topic, num_questions)

    print("\nSample Questions:")
    for i in range(min(5, len(questions))):
        q = questions[i]
        print(f"\nQ{i+1}: {q['question']}")
        for ans in q['answers']:
            marker = " (CORRECT)" if ans['correct'] else ""
            print(f"  {ans['letter']}. {ans['text']}{marker}")

    # Generate and display summary and tips
    summary = generator.generate_topic_summary(topic)
    tips = generator.generate_study_tips(topic)

    print(f"\n{summary}")
    print(f"\n{tips}")

    # Optionally save to file
    save_option = input("\nSave questions to file? (y/n): ")
    if save_option.lower() == 'y':
        filename = f"{topic.replace(' ', '_')}_mcqs.json"
        with open(filename, 'w') as f:
            json.dump({
                'topic': topic,
                'total_questions': len(questions),
                'questions': questions,
                'summary': summary,
                'study_tips': tips
            }, f, indent=2)
        print(f"Questions saved to {filename}")


if __name__ == "__main__":
    main()