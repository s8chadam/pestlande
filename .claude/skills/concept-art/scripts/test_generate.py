import unittest

from generate import build_command, build_prompt, find_thread_id


class GenerateTest(unittest.TestCase):
    def test_prompt_combines_master_prompt_and_description(self):
        prompt = build_prompt("MASTER", "a plague doctor", 0)
        self.assertLess(prompt.index("MASTER"), prompt.index("a plague doctor"))
        self.assertIn("style reference", prompt)
        self.assertNotIn("further attached images", prompt)

    def test_prompt_mentions_references_only_when_present(self):
        self.assertIn("further attached images", build_prompt("MASTER", "a gate", 2))

    def test_command_attaches_every_reference_and_reads_prompt_from_stdin(self):
        command = build_command("codex", ["a.png", "b.png"])
        self.assertEqual(command[-3:], ["--image=a.png", "--image=b.png", "-"])

    def test_thread_id_is_read_from_event_stream(self):
        events = 'noise\n{"type":"thread.started","thread_id":"abc"}\n{"type":"turn.started"}'
        self.assertEqual(find_thread_id(events), "abc")
        self.assertIsNone(find_thread_id("noise"))


if __name__ == "__main__":
    unittest.main()
