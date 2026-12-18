kill:
	@kill `pidof server`
	@ps -ef | grep "serve[r]"

nohup:
	@nohup ./run.sh &

build-html:
	uv run builder.py

build-server:
	go build -o main -v main.go

build: build-server build-html

rebuild: build run

report:
	./report.py

run:
	./run.sh
