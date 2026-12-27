"""Unit tests for the emotion detection function."""
import unittest

from EmotionDetection import emotion_detector


class TestEmotionDetection(unittest.TestCase):
    """Test the dominant emotion returned for several statements."""

    def test_joy(self):
        """Assert joy is the dominant emotion for a happy statement."""
        result = emotion_detector("I am glad this happened")
        self.assertEqual(result["dominant_emotion"], "joy")

    def test_anger(self):
        """Assert anger is the dominant emotion for an angry statement."""
        result = emotion_detector("I am really mad about this")
        self.assertEqual(result["dominant_emotion"], "anger")

    def test_disgust(self):
        """Assert disgust is the dominant emotion for a disgusted statement."""
        result = emotion_detector("I feel disgusted just hearing about this")
        self.assertEqual(result["dominant_emotion"], "disgust")

    def test_sadness(self):
        """Assert sadness is the dominant emotion for a sad statement."""
        result = emotion_detector("I am so sad about this")
        self.assertEqual(result["dominant_emotion"], "sadness")

    def test_fear(self):
        """Assert fear is the dominant emotion for an afraid statement."""
        result = emotion_detector("I am really afraid that this will happen")
        self.assertEqual(result["dominant_emotion"], "fear")

    def test_blank_input(self):
        """Assert a blank input yields None for every emotion."""
        result = emotion_detector("")
        self.assertIsNone(result["dominant_emotion"])
        self.assertIsNone(result["joy"])


if __name__ == '__main__':
    unittest.main()
