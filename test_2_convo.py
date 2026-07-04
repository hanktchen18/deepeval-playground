from deepeval import evaluate
from deepeval.test_case import ConversationalTestCase, Turn, TurnParams
from deepeval.metrics import ConversationalGEval

def test_correctness():
    professionalism_metric = ConversationalGEval(
        name='Professionalism',
        criteria='Determine whether the assistance answered the questions of the user in a professional and polite manner.',
        evaluation_params=[TurnParams.ROLE, TurnParams.CONTENT]
    )

    conversation_example_1 = ConversationalTestCase(
        turns = [
            Turn(role='user', content='Is Python an intepreted language?'),
            Turn(role='assistant', content='What a question? You don\'t even know this? duh?....'),
            Turn(role='user', content='What about C++?'),
            Turn(role='assistant', content='Compiled language you stupid shit.')
        ]
    )

    conversation_example_2 = ConversationalTestCase(
        turns = [
            Turn(role='user', content='Is Python an intepreted language?'),
            Turn(role='assistant', content='Yes, Python is an intepreted language.'),
            Turn(role='user', content='What about C++?'),
            Turn(role='assistant', content='C++ is compiled language.')
        ]
    )

    evaluate(test_cases=[conversation_example_1, conversation_example_2], metrics=[professionalism_metric])