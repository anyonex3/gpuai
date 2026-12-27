git clone https://github.com/gpuai-dev/gpuai-oss.git
cd gpuai-oss
docker compose -f deploy/docker-compose.yml --profile mock up -d --build

KEY=$(docker compose -f deploy/docker-compose.yml exec -T gpuctl gpuctl apikey create --name admin)
make build
echo "$KEY" | ./bin/gpu login --stdin

./bin/gpu pricing -o table
./bin/gpu instances create -t rtx_4090 -o table
./bin/gpu instances list -o table
