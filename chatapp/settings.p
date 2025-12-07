CHATTERBOT = {
    'name': 'RonakBot',
    'storage_adapter': 'chatterbot.storage.SQLStorageAdapter',
    'logic_adapters': [
        'chatterbot.logic.BestMatch',
        'chatterbot.logic.MathematicalEvaluation'
    ],
}

