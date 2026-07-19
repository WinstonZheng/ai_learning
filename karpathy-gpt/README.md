# Karpathy - Let's build GPT

跟着 [视频](https://www.youtube.com/watch?v=kCc8FmEb1nY) 一步步手撸 mini-GPT。

## 依赖

```bash
# 需要：python3 + torch
python3 -m pip install torch numpy  # 或用 conda
```

## 数据

```bash
# tinyshakespeare
curl -O https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt
```

## 进度

- [ ] Step 1: Bigram baseline（0-30 min）
- [ ] Step 2: Self-attention 直觉推导（30-60 min）
- [ ] Step 3: Multi-head + Positional embedding（60-90 min）
- [ ] Step 4: 完整 Transformer block + 训练生成（90-116 min）

## 参考

- 视频配套代码：https://github.com/karpathy/ng-video-lecture
- 最终生产版：https://github.com/karpathy/nanoGPT
