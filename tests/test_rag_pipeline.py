from studio.rag.chunking import chunk_text
def test_chunk_text(): assert chunk_text("one two three",chunk_size=2,overlap=1)==["one two","two three"]
