#!/bin/bash

# 背单词应用 Docker 部署脚本
# 使用方法: ./deploy.sh [命令] [环境]
# 命令: build, up, down, restart, logs, clean
# 环境: dev, prod

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 默认配置
DEFAULT_ENV="dev"
DEFAULT_COMMAND="up"
PROJECT_NAME="recite-words"
DOCKER_COMPOSE_FILE="docker-compose.yaml"

# 函数：打印彩色消息
print_message() {
    local color=$1
    local message=$2
    echo -e "${color}[$(date +'%Y-%m-%d %H:%M:%S')] ${message}${NC}"
}

# 函数：打印使用说明
show_usage() {
    echo "背单词应用 Docker 部署脚本"
    echo ""
    echo "使用方法:"
    echo "  $0 [命令] [环境]"
    echo ""
    echo "命令:"
    echo "  build     构建Docker镜像"
    echo "  up        启动服务 (默认)"
    echo "  down      停止服务"
    echo "  restart   重启服务"
    echo "  logs      查看日志"
    echo "  clean     清理资源"
    echo "  status    查看服务状态"
    echo "  shell     进入应用容器"
    echo "  db-shell  进入数据库容器"
    echo "  backup    备份数据库"
    echo "  restore   恢复数据库"
    echo ""
    echo "环境:"
    echo "  dev       开发环境 (默认)"
    echo "  prod      生产环境"
    echo ""
    echo "示例:"
    echo "  $0 build dev      # 构建开发环境镜像"
    echo "  $0 up prod        # 启动生产环境"
    echo "  $0 logs           # 查看日志"
    echo "  $0 clean          # 清理所有资源"
}

# 函数：检查Docker和Docker Compose
check_dependencies() {
    if ! command -v docker &> /dev/null; then
        print_message $RED "错误: Docker 未安装或未在PATH中"
        exit 1
    fi
    
    if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null; then
        print_message $RED "错误: Docker Compose 未安装或未在PATH中"
        exit 1
    fi
}

# 函数：获取Docker Compose命令
get_compose_cmd() {
    if command -v docker-compose &> /dev/null; then
        echo "docker-compose"
    else
        echo "docker compose"
    fi
}

# 函数：构建镜像
build_images() {
    local env=$1
    local compose_cmd=$(get_compose_cmd)
    
    print_message $BLUE "开始构建 ${env} 环境的Docker镜像..."
    
    if [ "$env" = "prod" ]; then
        $compose_cmd -f $DOCKER_COMPOSE_FILE --profile production build --no-cache
    else
        $compose_cmd -f $DOCKER_COMPOSE_FILE build --no-cache
    fi
    
    print_message $GREEN "镜像构建完成！"
}

# 函数：启动服务
start_services() {
    local env=$1
    local compose_cmd=$(get_compose_cmd)
    
    print_message $BLUE "启动 ${env} 环境服务..."
    
    # 创建必要的目录
    mkdir -p logs uploads
    
    if [ "$env" = "prod" ]; then
        $compose_cmd -f $DOCKER_COMPOSE_FILE --profile production up -d
    else
        $compose_cmd -f $DOCKER_COMPOSE_FILE up -d
    fi
    
    print_message $GREEN "服务启动完成！"
    
    # 等待服务就绪
    print_message $YELLOW "等待服务就绪..."
    sleep 10
    
    # 显示服务状态
    show_status
}

# 函数：停止服务
stop_services() {
    local compose_cmd=$(get_compose_cmd)
    
    print_message $BLUE "停止服务..."
    $compose_cmd -f $DOCKER_COMPOSE_FILE down
    print_message $GREEN "服务已停止！"
}

# 函数：重启服务
restart_services() {
    local env=$1
    
    print_message $BLUE "重启服务..."
    stop_services
    sleep 2
    start_services $env
}

# 函数：查看日志
show_logs() {
    local compose_cmd=$(get_compose_cmd)
    
    print_message $BLUE "显示服务日志..."
    $compose_cmd -f $DOCKER_COMPOSE_FILE logs -f --tail=100
}

# 函数：清理资源
clean_resources() {
    local compose_cmd=$(get_compose_cmd)
    
    print_message $YELLOW "警告: 这将删除所有容器、镜像、卷和网络！"
    read -p "确定要继续吗? (y/N): " -n 1 -r
    echo
    
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        print_message $BLUE "清理Docker资源..."
        
        # 停止并删除容器
        $compose_cmd -f $DOCKER_COMPOSE_FILE down -v --remove-orphans
        
        # 删除项目相关的镜像
        docker images | grep $PROJECT_NAME | awk '{print $3}' | xargs -r docker rmi -f
        
        # 清理未使用的资源
        docker system prune -f
        
        print_message $GREEN "清理完成！"
    else
        print_message $YELLOW "取消清理操作"
    fi
}

# 函数：显示服务状态
show_status() {
    local compose_cmd=$(get_compose_cmd)
    
    print_message $BLUE "服务状态:"
    $compose_cmd -f $DOCKER_COMPOSE_FILE ps
    
    echo ""
    print_message $BLUE "服务访问地址:"
    echo "  - API文档 (Swagger): http://localhost:8000/docs"
    echo "  - API文档 (ReDoc):   http://localhost:8000/redoc"
    echo "  - 健康检查:          http://localhost:8000/health"
    echo "  - MySQL:            localhost:3306"
}

# 函数：进入应用容器
enter_app_shell() {
    print_message $BLUE "进入应用容器..."
    docker exec -it ${PROJECT_NAME}-app /bin/bash
}

# 函数：进入数据库容器
enter_db_shell() {
    print_message $BLUE "进入数据库容器..."
    docker exec -it ${PROJECT_NAME}-mysql mysql -u recite_user -precite_password recite_words_db
}

# 函数：备份数据库
backup_database() {
    local backup_file="backup_$(date +%Y%m%d_%H%M%S).sql"
    
    print_message $BLUE "备份数据库到 ${backup_file}..."
    docker exec ${PROJECT_NAME}-mysql mysqldump -u recite_user -precite_password recite_words_db > $backup_file
    print_message $GREEN "数据库备份完成: ${backup_file}"
}

# 函数：恢复数据库
restore_database() {
    local backup_file=$1
    
    if [ -z "$backup_file" ]; then
        print_message $RED "错误: 请指定备份文件"
        echo "使用方法: $0 restore [备份文件]"
        exit 1
    fi
    
    if [ ! -f "$backup_file" ]; then
        print_message $RED "错误: 备份文件 ${backup_file} 不存在"
        exit 1
    fi
    
    print_message $YELLOW "警告: 这将覆盖现有数据库！"
    read -p "确定要继续吗? (y/N): " -n 1 -r
    echo
    
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        print_message $BLUE "从 ${backup_file} 恢复数据库..."
        docker exec -i ${PROJECT_NAME}-mysql mysql -u recite_user -precite_password recite_words_db < $backup_file
        print_message $GREEN "数据库恢复完成！"
    else
        print_message $YELLOW "取消恢复操作"
    fi
}

# 主函数
main() {
    local command=${1:-$DEFAULT_COMMAND}
    local env=${2:-$DEFAULT_ENV}
    
    # 检查依赖
    check_dependencies
    
    case $command in
        "help"|"--help"|"-h")
            show_usage
            ;;
        "build")
            build_images $env
            ;;
        "up")
            start_services $env
            ;;
        "down")
            stop_services
            ;;
        "restart")
            restart_services $env
            ;;
        "logs")
            show_logs
            ;;
        "clean")
            clean_resources
            ;;
        "status")
            show_status
            ;;
        "shell")
            enter_app_shell
            ;;
        "db-shell")
            enter_db_shell
            ;;
        "backup")
            backup_database
            ;;
        "restore")
            restore_database $env
            ;;
        *)
            print_message $RED "错误: 未知命令 '$command'"
            echo ""
            show_usage
            exit 1
            ;;
    esac
}

# 执行主函数
main "$@"