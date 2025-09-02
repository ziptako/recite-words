@echo off
REM 背单词应用 Docker 部署脚本 (Windows版本)
REM 使用方法: deploy.bat [命令] [环境]
REM 命令: build, up, down, restart, logs, clean
REM 环境: dev, prod

setlocal enabledelayedexpansion

REM 默认配置
set DEFAULT_ENV=dev
set DEFAULT_COMMAND=up
set PROJECT_NAME=recite-words
set DOCKER_COMPOSE_FILE=docker-compose.yaml

REM 获取参数
set COMMAND=%1
set ENV=%2

if "%COMMAND%"=="" set COMMAND=%DEFAULT_COMMAND%
if "%ENV%"=="" set ENV=%DEFAULT_ENV%

REM 函数：打印消息
:print_message
echo [%date% %time%] %~1
goto :eof

REM 函数：打印使用说明
:show_usage
echo 背单词应用 Docker 部署脚本 (Windows版本)
echo.
echo 使用方法:
echo   %~nx0 [命令] [环境]
echo.
echo 命令:
echo   build     构建Docker镜像
echo   up        启动服务 (默认)
echo   down      停止服务
echo   restart   重启服务
echo   logs      查看日志
echo   clean     清理资源
echo   status    查看服务状态
echo   shell     进入应用容器
echo   db-shell  进入数据库容器
echo   backup    备份数据库
echo   restore   恢复数据库
echo.
echo 环境:
echo   dev       开发环境 (默认)
echo   prod      生产环境
echo.
echo 示例:
echo   %~nx0 build dev      # 构建开发环境镜像
echo   %~nx0 up prod        # 启动生产环境
echo   %~nx0 logs           # 查看日志
echo   %~nx0 clean          # 清理所有资源
goto :eof

REM 函数：检查Docker和Docker Compose
:check_dependencies
docker --version >nul 2>&1
if errorlevel 1 (
    call :print_message "错误: Docker 未安装或未在PATH中"
    exit /b 1
)

docker-compose --version >nul 2>&1
if errorlevel 1 (
    docker compose version >nul 2>&1
    if errorlevel 1 (
        call :print_message "错误: Docker Compose 未安装或未在PATH中"
        exit /b 1
    )
    set COMPOSE_CMD=docker compose
) else (
    set COMPOSE_CMD=docker-compose
)
goto :eof

REM 函数：构建镜像
:build_images
call :print_message "开始构建 %ENV% 环境的Docker镜像..."

if "%ENV%"=="prod" (
    %COMPOSE_CMD% -f %DOCKER_COMPOSE_FILE% --profile production build --no-cache
) else (
    %COMPOSE_CMD% -f %DOCKER_COMPOSE_FILE% build --no-cache
)

if errorlevel 1 (
    call :print_message "错误: 镜像构建失败"
    exit /b 1
)

call :print_message "镜像构建完成！"
goto :eof

REM 函数：启动服务
:start_services
call :print_message "启动 %ENV% 环境服务..."

REM 创建必要的目录
if not exist "logs" mkdir logs
if not exist "uploads" mkdir uploads

if "%ENV%"=="prod" (
    %COMPOSE_CMD% -f %DOCKER_COMPOSE_FILE% --profile production up -d
) else (
    %COMPOSE_CMD% -f %DOCKER_COMPOSE_FILE% up -d
)

if errorlevel 1 (
    call :print_message "错误: 服务启动失败"
    exit /b 1
)

call :print_message "服务启动完成！"

REM 等待服务就绪
call :print_message "等待服务就绪..."
timeout /t 10 /nobreak >nul

REM 显示服务状态
call :show_status
goto :eof

REM 函数：停止服务
:stop_services
call :print_message "停止服务..."
%COMPOSE_CMD% -f %DOCKER_COMPOSE_FILE% down

if errorlevel 1 (
    call :print_message "错误: 服务停止失败"
    exit /b 1
)

call :print_message "服务已停止！"
goto :eof

REM 函数：重启服务
:restart_services
call :print_message "重启服务..."
call :stop_services
timeout /t 2 /nobreak >nul
call :start_services
goto :eof

REM 函数：查看日志
:show_logs
call :print_message "显示服务日志..."
%COMPOSE_CMD% -f %DOCKER_COMPOSE_FILE% logs -f --tail=100
goto :eof

REM 函数：清理资源
:clean_resources
echo 警告: 这将删除所有容器、镜像、卷和网络！
set /p CONFIRM=确定要继续吗? (y/N): 

if /i "%CONFIRM%"=="y" (
    call :print_message "清理Docker资源..."
    
    REM 停止并删除容器
    %COMPOSE_CMD% -f %DOCKER_COMPOSE_FILE% down -v --remove-orphans
    
    REM 删除项目相关的镜像
    for /f "tokens=3" %%i in ('docker images ^| findstr %PROJECT_NAME%') do (
        docker rmi -f %%i 2>nul
    )
    
    REM 清理未使用的资源
    docker system prune -f
    
    call :print_message "清理完成！"
) else (
    call :print_message "取消清理操作"
)
goto :eof

REM 函数：显示服务状态
:show_status
call :print_message "服务状态:"
%COMPOSE_CMD% -f %DOCKER_COMPOSE_FILE% ps

echo.
call :print_message "服务访问地址:"
echo   - API文档 (Swagger): http://localhost:8000/docs
echo   - API文档 (ReDoc):   http://localhost:8000/redoc
echo   - 健康检查:          http://localhost:8000/health
echo   - MySQL:            localhost:3306
goto :eof

REM 函数：进入应用容器
:enter_app_shell
call :print_message "进入应用容器..."
docker exec -it %PROJECT_NAME%-app /bin/bash
goto :eof

REM 函数：进入数据库容器
:enter_db_shell
call :print_message "进入数据库容器..."
    docker exec -it %PROJECT_NAME%-mysql mysql -u recite_user -precite_password recite_words_db
goto :eof

REM 函数：备份数据库
:backup_database
for /f "tokens=2 delims==" %%i in ('wmic OS Get localdatetime /value') do set datetime=%%i
set backup_file=backup_%datetime:~0,8%_%datetime:~8,6%.sql

call :print_message "备份数据库到 %backup_file%..."
    docker exec %PROJECT_NAME%-mysql mysqldump -u recite_user -precite_password recite_words_db > %backup_file%

if errorlevel 1 (
    call :print_message "错误: 数据库备份失败"
    exit /b 1
)

call :print_message "数据库备份完成: %backup_file%"
goto :eof

REM 函数：恢复数据库
:restore_database
if "%ENV%"=="" (
    call :print_message "错误: 请指定备份文件"
    echo 使用方法: %~nx0 restore [备份文件]
    exit /b 1
)

if not exist "%ENV%" (
    call :print_message "错误: 备份文件 %ENV% 不存在"
    exit /b 1
)

echo 警告: 这将覆盖现有数据库！
set /p CONFIRM=确定要继续吗? (y/N): 

if /i "%CONFIRM%"=="y" (
    call :print_message "从 %ENV% 恢复数据库..."
    docker exec -i %PROJECT_NAME%-mysql mysql -u recite_user -precite_password recite_words_db < "%ENV%"
    
    if errorlevel 1 (
        call :print_message "错误: 数据库恢复失败"
        exit /b 1
    )
    
    call :print_message "数据库恢复完成！"
) else (
    call :print_message "取消恢复操作"
)
goto :eof

REM 主程序
:main
REM 检查依赖
call :check_dependencies
if errorlevel 1 exit /b 1

REM 根据命令执行相应操作
if "%COMMAND%"=="help" goto show_usage
if "%COMMAND%"=="--help" goto show_usage
if "%COMMAND%"=="-h" goto show_usage
if "%COMMAND%"=="build" goto build_images
if "%COMMAND%"=="up" goto start_services
if "%COMMAND%"=="down" goto stop_services
if "%COMMAND%"=="restart" goto restart_services
if "%COMMAND%"=="logs" goto show_logs
if "%COMMAND%"=="clean" goto clean_resources
if "%COMMAND%"=="status" goto show_status
if "%COMMAND%"=="shell" goto enter_app_shell
if "%COMMAND%"=="db-shell" goto enter_db_shell
if "%COMMAND%"=="backup" goto backup_database
if "%COMMAND%"=="restore" goto restore_database

REM 未知命令
call :print_message "错误: 未知命令 '%COMMAND%'"
echo.
goto show_usage

REM 调用主程序
call :main

REM 结束
endlocal
exit /b 0