.PHONY: build serve clean

build: clean
	@bash ./build_all.sh

serve: clean
	@bash ./serve_all.sh

clean:
	rm -rf ./book
