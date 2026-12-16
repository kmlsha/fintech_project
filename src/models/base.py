from .Logistic_Regression import logistic_regression_runner
from .Random_Forest import random_forest_runner
from .Extra_Tree_Classifier import extra_tree_classifier_runner

async def common_runner(to_run):
    if to_run == '':
        return ""
    
    if to_run == 'logistic_regression':
        res_logistic = await logistic_regression_runner()
        print("res_logistic:", res_logistic)
        return {'logistic_regression': res_logistic}
    
    if to_run == 'random_forest':
        res_random_forest = await random_forest_runner()
        print("res_random_forest:", res_random_forest)
        return {'random_forest': res_random_forest}

    if to_run == 'extra_tree_classifier':
        res_extra_tree = await extra_tree_classifier_runner()
        print("res_extra_tree:", res_extra_tree)
        return {'extra_tree_classifier': res_extra_tree}

    if to_run == 'all':
        res_logistic = await logistic_regression_runner()
        res_random_forest = await random_forest_runner()
        res_extra_tree = await extra_tree_classifier_runner()

        return {
            'logistic_regression': res_logistic or None,
            'random_forest': res_random_forest or None,
            'extra_tree_classifier': res_extra_tree or None
        }
