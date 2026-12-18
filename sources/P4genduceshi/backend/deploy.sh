#!/bin/bash
set -e

# P4 跟读测试后端 - Debian/Ubuntu 一键部署脚本
# 运行前请确保：
# 1. 本脚本在服务器上执行
# 2. backend 目录已上传到 /root/p4-backend-temp（或修改 SRC_DIR）
# 3. DeepSeek：在 p4-backend-deepseek.service 填 AI_API_KEY
#    或腾讯：在 p4-backend.service 填 TENCENT_SECRET_*
#
# 默认部署 DeepSeek ASR：
#   ASR_BACKEND=deepseek ./deploy.sh
# 旧腾讯版：
#   ASR_BACKEND=tencent ./deploy.sh

SRC_DIR="/root/p4-backend-temp"
APP_DIR="/opt/p4-backend"
SERVICE_FILE="/etc/systemd/system/p4-backend.service"
ASR_BACKEND="${ASR_BACKEND:-deepseek}"

echo "=== P4 后端部署脚本（ASR_BACKEND=$ASR_BACKEND）==="

# 1. 安装依赖
echo "[1/6] 安装系统依赖..."
apt-get update
apt-get install -y python3 python3-pip python3-venv ffmpeg curl

# 2. 创建应用目录
echo "[2/6] 创建应用目录..."
mkdir -p "$APP_DIR"

# 3. 复制后端代码
if [ ! -d "$SRC_DIR" ]; then
    echo "错误：找不到源码目录 $SRC_DIR"
    echo "请先把 backend 目录上传到 $SRC_DIR"
    exit 1
fi

echo "[3/6] 复制后端代码..."
cp -r "$SRC_DIR"/* "$APP_DIR/"

# 4. 创建 Python 虚拟环境
echo "[4/6] 创建虚拟环境并安装依赖..."
cd "$APP_DIR"
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
if [ "$ASR_BACKEND" = "tencent" ]; then
    pip install -r requirements_tencent.txt
    UNIT_SRC="$APP_DIR/p4-backend.service"
else
    pip install -r requirements_deepseek.txt
    UNIT_SRC="$APP_DIR/p4-backend-deepseek.service"
fi

# 5. 安装 systemd 服务
echo "[5/6] 安装 systemd 服务..."
if [ -f "$UNIT_SRC" ]; then
    cp "$UNIT_SRC" "$SERVICE_FILE"
    systemctl daemon-reload
    systemctl enable p4-backend
else
    echo "错误：找不到服务文件 $UNIT_SRC"
    exit 1
fi

# 6. 启动服务
echo "[6/6] 启动后端服务..."
systemctl restart p4-backend

echo ""
echo "=== 部署完成 ==="
echo "查看状态: systemctl status p4-backend"
echo "查看日志: journalctl -u p4-backend -f"
echo "健康检查: curl http://127.0.0.1:8000/health"
echo "测试接口: curl http://<你的服务器公网IP>:8000/"
