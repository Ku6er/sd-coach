"""A deterministic teaching model, with no cloud calls or real storage."""
import unittest


class Worker:
    def __init__(self, store):
        self.store = store

    def edit(self, account, note, text, rejected=False):
        if rejected or (account, note) not in self.store:
            return False
        self.store[account, note] = text
        return True

    def read(self, account, note):
        return self.store.get((account, note))


def backlog(rate, workers, storage_rate=200):
    pending = 0
    for _ in range(60):
        pending = max(0, pending + rate - min(100 * workers, storage_rate))
    return pending


class NotesTests(unittest.TestCase):
    def test_r1_and_r3(self):
        store = {("owner", 7): ""}
        app = Worker(store)
        self.assertTrue(app.edit("owner", 7, "milk"))
        app = Worker(store)
        self.assertFalse(app.edit("owner", 7, "lost", rejected=True))
        self.assertEqual(app.read("owner", 7), "milk")
        self.assertTrue(app.edit("owner", 7, "bread"))
        self.assertEqual(app.read("owner", 7), "bread")

    def test_r2(self):
        app = Worker({("owner", 7): "milk"})
        self.assertIsNone(app.read("other", 7))
        self.assertFalse(app.edit("other", 7, "bread"))
        self.assertEqual(app.read("owner", 7), "milk")

    def test_r4(self):
        self.assertEqual([backlog(r, 1) for r in (80, 100, 120)], [0, 0, 1200])
        self.assertEqual(backlog(120, 2), 0)
        self.assertEqual(backlog(120, 2, 90), 1800)
        self.assertEqual(backlog(120, 2, 120), 0)


if __name__ == "__main__":
    unittest.main()
