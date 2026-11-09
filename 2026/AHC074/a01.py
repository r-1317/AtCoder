import os
from typing import Tuple, List
import sys

MyPC = os.path.basename(__file__) != "Main.py"
if MyPC:
  from icecream import ic
  ic.disable()
else:
  def ic(*args):
    return None

ic.enable() if MyPC else None

"""
## ストーリー
高橋店長は、ロボットが調理を担当する喫茶店「F喫茶」を開業することにした。 
店で働く調理用のロボットは、バーコードを見せると、それに対応する商品を作ってくれる。 F喫茶では多数の商品を提供する予定であり、高橋店長は各商品のバーコードを一枚ずつ紙に印刷しておくつもりだった。 
ところが開店当日になって、全ての商品のバーコードを印刷するには紙の枚数が足りないことに気がついた。
そこで高橋店長は、白・黒の模様を印刷し、ところどころに穴を開けた紙を重ね合わせることを思いついた。
重ね順を変えて様々なバーコードを表示できれば、商品数より少ない枚数の紙で全種類に対応できるはずである。
紙は専用の装置に重ねて入れ、正面に露出している部分をつまんで引き出し、好きな位置に差し戻すことができる。
今日提供する商品と、それぞれに対応するバーコードは決まっているが、注文が入る順番は分からない。
高橋店長は、開店前に紙の模様を工夫しておき、営業中の注文ミスと紙の入れ替えをなるべく少なくしたいと考えている。
限られた枚数の紙の設計と操作を工夫して、次々に届く注文を手際よくロボットに伝えてほしい。

## 概要
- バーコードの紙が192枚ある。
- 紙には64個の窓があり、白・黒・穴の3種類の状態がある。
- 白は`0`、黒は`1`、穴は`.`で表される。
- 窓から見えるマスが1つでもあるか紙は、取り出して任意の位置に差し戻すことができる。
- その操作を繰り返して、バーコードのパターンを作ることができる。
"""

N = 64  # バーコードの窓の数。64固定
K = 192  # 紙の枚数。192固定
P = 256  # 商品の種類数。256固定
R = 1024  # 注文の回数。1024固定

def main():
  _, _, _, _ = map(int, input().split())  # N, K, P, Rは固定値なので無視
  patterns: List[str] = [input() for _ in range(P)]  # バーコードのパターンを商品の種類数分読み込む

  total_cost = 0
  papers: List[str] = []
  for i in range(N):
    paper = "." * N  # 初期状態は全て穴
    paper_black = paper[:i] + "1" + paper[i+1:]  # i番目の窓を黒にする
    papers.append(paper_black)
    paper_white = paper[:i] + "0" + paper[i+1:]  # i番目の窓を白にする
    papers.append(paper_white)
  for _ in range(K - 2 * N):
    papers.append("." * N)  # 残りの紙は全て穴

  for paper in papers:
    print(paper)  # 紙の模様を出力

  paper_order: List[int] = list(range(K))  # 紙の順番を初期化

  # ここからはこの解法固有の実装
  barcode = ["1"] * N  # 初期状態は全て黒
  for _ in range(R):
    order = int(input())  # 注文の番号を読み込む
    pattern = patterns[order]  # 注文に対応するバーコードのパターンを取得
    operations = []  # 入れ替え操作のリスト
    for i in range(N):
      p = pattern[i]
      if p != barcode[i]:  # 現在のバーコードと異なる場合
        operations.append((paper_order[i * 2], i * 2 + 1))
        paper_order[i * 2], paper_order[i * 2 + 1] = paper_order[i * 2 + 1], paper_order[i * 2]  # 紙の入れ替え
        barcode[i] = p
    print(len(operations))  # 操作の数を出力
    for op in operations:
      print(op[0], op[1])  # 操作の詳細を出力
    total_cost += len(operations)

  print("total_cost:", total_cost, file=sys.stderr)  # 合計コストを標準エラー出力に出力

if __name__ == "__main__":
  main()