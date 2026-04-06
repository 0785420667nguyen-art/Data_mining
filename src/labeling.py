class SentimentLabeler:
    """
    Mục tiêu: Gán nhãn sentiment đơn giản
        - 1: positive
        - 0: negative
        - -1: không xác định
    """

    def __init__(self):
        self.positive_words = {
            "good", "great", "excellent", "amazing", "awesome",
            "love", "nice", "best", "wonderful", "fantastic",
            "beautiful", "perfect", "favorite", "enjoy"
        }

        self.negative_words = {
            "bad", "terrible", "awful", "hate", "worst",
            "boring", "poor", "ugly", "annoying",
            "disappointing", "slow", "broken", "horrible"
        }

    def label(self, text):
        words = text.split()

        positive_count = sum(word in self.positive_words for word in words)
        negative_count = sum(word in self.negative_words for word in words)

        if positive_count > negative_count:
            return 1
        elif negative_count > positive_count:
            return 0
        else:
            return -1