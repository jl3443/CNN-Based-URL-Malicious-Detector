#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from flask import Flask, render_template, request, jsonify
import pickle
import tensorflow as tf
import numpy as np
from utils import *

app = Flask(__name__)

# CONFIG
checkpoint_path = "./checkpoints/model-81000"
char_dict_path = "./dictionaries/full_dataset_bs256chars_dict.p"
max_len_chars = 200

# 全局变量存储模型和字典
model_data = None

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
        
        # 计算两个类的概率
        exp_scores = np.exp(score)
        probabilities = exp_scores / np.sum(exp_scores, axis=1, keepdims=True)
        
        benign_prob = float(probabilities[0][0])
        malicious_prob = float(probabilities[0][1])
        
        confidence = float(probabilities[0][label])
        result = "MALICIOUS" if label == 1 else "BENIGN"

        return {
            'result': result,
            'confidence': confidence,
            'benign_prob': benign_prob,
            'malicious_prob': malicious_prob,
            'url': url
        }
    except Exception as e:
        return {
            'result': 'ERROR',
            'confidence': 0.0,
            'error': str(e),
            'url': url
        }

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/classify', methods=['POST'])
def classify_url():
    url = request.json.get('url', '').strip()
    
    if not url:
        return jsonify({'error': '请输入URL'})
    
    # 使用全局模型数据
    if model_data is None:
        return jsonify({'error': '模型未加载'})
    
    sess, input_x_char_seq, dropout_keep_prob, predictions, scores = model_data['model']
    chars_dict = model_data['chars_dict']
    
    result = predict_url(sess, input_x_char_seq, dropout_keep_prob, predictions, scores, url, chars_dict)
    
    return jsonify(result)

if __name__ == '__main__':
    print("正在加载模型...")
    
    # 加载模型和字典
    sess, input_x_char_seq, dropout_keep_prob, predictions, scores = load_model()
    if sess is None:
        print("❌ 模型加载失败")
        exit(1)
    
    with open(char_dict_path, 'rb') as f:
        chars_dict = pickle.load(f)
    
    # 存储到全局变量
    model_data = {
        'model': (sess, input_x_char_seq, dropout_keep_prob, predictions, scores),
        'chars_dict': chars_dict
    }
    
    print("✅ 模型加载成功！")
    print("🌐 启动Web界面...")
    print("📱 在浏览器中打开: http://localhost:5000")
    
    app.run(host='0.0.0.0', port=5000, debug=False)