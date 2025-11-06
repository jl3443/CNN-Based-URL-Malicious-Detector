#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pickle
import tensorflow as tf
import numpy as np
import qrcode
from utils import *

# CONFIG
checkpoint_path = "./checkpoints/model-81000"
char_dict_path = "./dictionaries/full_dataset_bs256chars_dict.p"
max_len_chars = 200

def load_model():
    """加载训练好的模型"""
    try:
        graph = tf.Graph()
        with graph.as_default():
            session_conf = tf.compat.v1.ConfigProto(allow_soft_placement=True)
            sess = tf.compat.v1.Session(config=session_conf)
            with sess.as_default():
                saver = tf.compat.v1.train.import_meta_graph(checkpoint_path + ".meta")
                saver.restore(sess, checkpoint_path)

                input_x_char_seq = graph.get_operation_by_name("input_x_char_seq").outputs[0]
                dropout_keep_prob = graph.get_operation_by_name("dropout_keep_prob").outputs[0]
                predictions = graph.get_operation_by_name("output/predictions").outputs[0]
                scores = graph.get_operation_by_name("output/scores").outputs[0]

        print("✅ Model loaded successfully. Ready to classify URLs.")
        return sess, input_x_char_seq, dropout_keep_prob, predictions, scores
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return None, None, None, None, None

def predict_url(sess, input_x_char_seq, dropout_keep_prob, predictions, scores, url, chars_dict):
    """预测单个URL"""
    try:
        chared_id_x = char_id_x([url.strip()], chars_dict, max_len_chars)
        padded = pad_seq_in_word(chared_id_x, max_len_chars)
        x_char_seq = np.expand_dims(padded[0], axis=0)

        feed_dict = {
            input_x_char_seq: x_char_seq,
            dropout_keep_prob: 1.0
        }

        pred, score = sess.run([predictions, scores], feed_dict)

        label = int(pred[0])
        
        # 修正置信度计算 - 使用numpy的softmax
        exp_scores = np.exp(score)
        probabilities = exp_scores / np.sum(exp_scores, axis=1, keepdims=True)
        confidence = float(probabilities[0][label])

        result = "MALICIOUS" if label == 1 else "BENIGN"
        return result, confidence
    except Exception as e:
        print(f"❌ Error predicting URL {url}: {e}")
        return "ERROR", 0.0

def create_qr(url, output_path="output_qr.png"):
    """生成URL的二维码"""
    try:
        img = qrcode.make(url)
        img.save(output_path)
        print(f"✅ QR Code saved as {output_path}")
    except Exception as e:
        print(f"❌ Error creating QR code: {e}")

def main(url_list=None, generate_qr=False):
    """主函数"""
    print("=== URL Classifier Interface ===\n")
    
    # 加载字典
    try:
        with open(char_dict_path, 'rb') as f:
            chars_dict = pickle.load(f)
        print("✅ Dictionary loaded successfully.")
    except Exception as e:
        print(f"❌ Error loading dictionary: {e}")
        return

    # 加载模型
    sess, input_x_char_seq, dropout_keep_prob, predictions, scores = load_model()
    if sess is None:
        return

    # 如果没有提供URL列表，使用默认的测试URL
    if url_list is None:
        url_list = [
            "https://www.google.com",
            "https://www.youtube.com", 
            "https://www.facebook.com",
            "https://www.golwithd-pagne.sendsmtp.com/",
            "https://www.saudiing-cord.wikaba.com/"
        ]

    print(f"\n📋 Classifying {len(url_list)} URLs...\n")
    
    # 分类每个URL
    for i, url in enumerate(url_list, 1):
        print(f"[{i}/{len(url_list)}] Analyzing: {url}")
        result, confidence = predict_url(
            sess, input_x_char_seq, dropout_keep_prob, predictions, scores, url, chars_dict
        )
        print(f"   Result: {result} (confidence = {confidence:.4f})\n")

        if generate_qr:
            create_qr(url, f"qr_code_{i}.png")

    print("✅ Classification completed!")

def interactive_mode():
    """交互模式"""
    print("=== Interactive URL Classifier ===\n")
    
    # 加载字典和模型
    try:
        with open(char_dict_path, 'rb') as f:
            chars_dict = pickle.load(f)
        sess, input_x_char_seq, dropout_keep_prob, predictions, scores = load_model()
        if sess is None:
            return
    except Exception as e:
        print(f"❌ Error loading model/dictionary: {e}")
        return

    print("请输入URL进行分类 (输入 'quit' 退出):")
    
    while True:
        url = input("\n请输入URL: ").strip()
        if url.lower() in ['quit', 'exit', 'q', '退出']:
            print("👋 再见！")
            break
        if not url:
            continue
            
        result, confidence = predict_url(
            sess, input_x_char_seq, dropout_keep_prob, predictions, scores, url, chars_dict
        )
        print(f"结果: {result} (置信度: {confidence:.4f})")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "--batch":
            # 批量模式
            url_list = sys.argv[2:]
            main(url_list, generate_qr=False)
        elif sys.argv[1] == "--test":
            # 测试模式
            test_urls = [
                "br-icloud.com.br",
                "mp3raid.com/music/krizz_kaliko.html",
                "bopsecrets.org/rexroth/cr/1.htm",
                "http://www.garage-pirenne.be/index.php?option=com_content&view=article&id=70&vsig70_0=15",
                "http://adventure-nicaragua.net/index.php?option=com_mailto&tmpl=component&link=aHR0cDovL2FkdmVudHVyZS1uaWNhcmFndWEubmV0L2luZGV4LnBocD9vcHRpb249Y29tX2NvbnRlbnQmdmlldz1hcnRpY2xlJmlkPTg2Jkl0ZW1pZD0xMDc",
                "http://buzzfil.net/m/show-art/ils-etaient-loin-de-s-imaginer-que-le-hibou-allait-faire-ceci-quand-ils-filmaient-2.html",
                "espn.go.com/nba/player/_/id/3457/brandon-rush",
                "yourbittorrent.com/?q=anthony-hamilton-soulife",
                "http://www.pashminaonline.com/pure-pashminas",
                "allmusic.com/album/crazy-from-the-heat-r16990"
            ]
            main(test_urls, generate_qr=False)
        else:
            # 从命令行参数获取URL列表
            url_list = sys.argv[1:]
            main(url_list, generate_qr=False)
    else:
        # 默认进入交互模式
        interactive_mode()