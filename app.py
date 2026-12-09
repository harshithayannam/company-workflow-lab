import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
log = logging.getLogger("lab")

def word_count(text: str) -> int:
	"""Return the number of words intext."""
	return len(text.split())

def health() -> dict:
	return {"status": "ok"}

if __name__ == "__main__":
	log.info("service starting")
	print(word_count("software is a team sport"))
	print(health())
