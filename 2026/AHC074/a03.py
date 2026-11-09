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

BLANK_WIDTH = 8  # キャッシュの紙の空いている部分の幅

def get_barcode(papers: List[str], paper_order: List[int]) -> str:
  """
  現在の紙の順番からバーコードを生成する。

  Args:
    papers: 紙の模様のリスト
    paper_order: 紙の順番

  Returns:
    現在のバーコード
  """
  barcode = ["0"] * N  # 初期状態は全て白
  for i in range(N):
    idx = 0
    while idx < K and papers[paper_order[idx]][i] == ".":
      idx += 1
    if idx < K:
      barcode[i] = papers[paper_order[idx]][i]  # 最初に見える紙の色をバーコードに反映
  return "".join(barcode)

def move_paper(papers: List[str], paper_order: List[int], k: int, d: int) -> Tuple[Tuple[int, int], List[int]]:
  """
  紙kを上からd番目に差し込む操作を行う。

  Args:
    papers: 紙の模様
    paper_order: 紙の順番
    barcode: 現在のバーコード
    k: 差し込む紙の番号
    d: 差し込む位置

  Returns:
    操作の結果と更新された紙の順番とバーコード
  """
  # 紙kを上からd番目に差し込む
  new_paper_order = paper_order[:]
  paper_k = new_paper_order.pop(paper_order.index(k))  # ここは計算量に改善の余地あり
  # ic(paper_k, d, paper_order.index(k))
  new_paper_order.insert(d, paper_k)
  # バーコードを更新  #
  # new_barcode = get_barcode(papers, new_paper_order)
  return (k, d), new_paper_order

def top_idx(papers: List[str], paper_order: List[int], i: int) -> int:
  """
  i番目の窓で最初に見える紙の番号を返す。

  Args:
    papers: 紙の模様
    paper_order: 紙の順番
    i: 窓の番号

  Returns:
    i番目の窓で最初に見える紙の番号
  """
  idx = 0
  while idx < K and papers[paper_order[idx]][i] == ".":
    idx += 1
  if idx < K:
    return paper_order[idx]
  else:
    return -1  # 見える紙がない場合は-1を返す

def main():
  _, _, _, _ = map(int, input().split())  # N, K, P, Rは固定値なので無視
  patterns: List[str] = [input() for _ in range(P)]  # バーコードのパターンを商品の種類数分読み込む

  total_cost = 0
  papers: List[str] = []
  for i in range(N):  # すべての窓を黒と白にする紙を作る
    paper = "." * N  # 初期状態は全て穴
    paper_black = paper[:i] + "1" + paper[i+1:]  # i番目の窓を黒にする
    papers.append(paper_black)
    paper_white = paper[:i] + "0" + paper[i+1:]  # i番目の窓を白にする
    papers.append(paper_white)
  # 残りの枚数はキャッシュとする
  depth = (K - 2 * N)  // BLANK_WIDTH  # 1つの窓あたりのキャッシュの深さ
  paper_idx = 0  # 次にキャッシュに入れる紙の番号
  cache_dict = {}  # 紙の番号とキャッシュのindexの対応を保持する辞書
  for i in range(BLANK_WIDTH):
    for j in range(depth):
      cache_paper = "." * BLANK_WIDTH + patterns[paper_idx][BLANK_WIDTH:]  # キャッシュの紙は最初の方の窓を穴にする
      cache_paper = cache_paper[:i] + patterns[paper_idx][i] + cache_paper[i+1:]  # i番目の窓を元の紙の色にする
      # ic(cache_paper)
      cache_dict[paper_idx] = len(papers)  # キャッシュの紙の番号とそのindexを記録
      papers.append(cache_paper)
      paper_idx += 1
  for paper in papers:
    print(paper)  # 紙の模様を出力

  # ic(papers)
  # sys.exit()

  paper_order: List[int] = list(range(K))  # 紙の順番を初期化

  # ここからはこの解法固有の実装
  barcode = ["1"] * N  # 初期状態は全て黒
  for _ in range(R):
    order = int(input())  # 注文の番号を読み込む
    pattern = patterns[order]  # 注文に対応するバーコードのパターンを取得
    operations = []  # 入れ替え操作のリスト
    if paper_order[0] >= 2 * N:  # キャッシュが先頭にあったらそれを末尾に移動する
      pinch = (paper_order[0] - 2 * N) // BLANK_WIDTH  # 当該キャッシュのつまみの位置を計算
      cache_bottom = 2 * N + (pinch + 1) * BLANK_WIDTH - 1  # キャッシュの一番下のindex
      operation, paper_order = move_paper(papers, paper_order, paper_order[0], cache_bottom)  # キャッシュの一番下に移動
      operations.append(operation)
      # 黒と白の紙をもとの位置に戻す
      black_paper_idx = pinch * 2  # 黒の紙のindex
      white_paper_idx = pinch * 2 + 1  # 白の紙のindex
      while top_idx(papers, paper_order, pinch) != black_paper_idx:  # 黒の紙が先頭に来るまで繰り返す
        operation, paper_order = move_paper(papers, paper_order, top_idx(papers, paper_order, pinch), cache_bottom)  # キャッシュの一番下に移動
        operations.append(operation)
      operation, paper_order = move_paper(papers, paper_order, black_paper_idx, pinch * 2)  # 黒の紙をもとの位置に戻す
      operations.append(operation)
      
    barcode = get_barcode(papers, paper_order)  # バーコードを更新

    if order in cache_dict:  # 注文のパターンがキャッシュに含まれている場合は、それを一番上に持っていって穴の部分を埋める
      cache_idx = cache_dict[order]  # キャッシュのindexを取得
      pinch = (cache_idx - 2 * N) // BLANK_WIDTH  # キャッシュの中での位置を計算
      # キャッシュの空欄の部分を先に埋める
      for i in range(BLANK_WIDTH):
        if i == pinch:
          continue  # pinchの位置は揃える必要がないのでスキップ
        p = pattern[i]
        if p != barcode[i]:  # 現在のバーコードと異なる場合
          operations.append((paper_order[i * 2], i * 2 + 1))
          paper_order[i * 2], paper_order[i * 2 + 1] = paper_order[i * 2 + 1], paper_order[i * 2]  # 紙の入れ替え  # ここはindexがあっているか不安
      # pinchの上にある黒と白の紙を末尾に移動する
      black_paper_idx = pinch * 2  # 黒の紙のindex
      white_paper_idx = pinch * 2 + 1  # 白の紙のindex
      cache_bottom = 2 * N + (pinch + 1) * BLANK_WIDTH - 1  # キャッシュの一番下のindex
      operation, paper_order = move_paper(papers, paper_order, black_paper_idx, cache_bottom)  # 黒の紙を末尾に移動
      operations.append(operation)
      operation, paper_order = move_paper(papers, paper_order, white_paper_idx, cache_bottom)  # 白の紙を末尾に移動
      operations.append(operation)
      ic(order, pinch, cache_bottom, cache_dict[order], top_idx(papers, paper_order, pinch))
      while top_idx(papers, paper_order, pinch) != cache_dict[order]:  # キャッシュの先頭に注文のパターンが来るまで繰り返す
        operation, paper_order = move_paper(papers, paper_order, top_idx(papers, paper_order, pinch), cache_bottom)  # キャッシュの一番下に移動
        operations.append(operation)
      # 目的のキャッシュを全体の先頭に持ってくる
      operation, paper_order = move_paper(papers, paper_order, cache_dict[order], 0)  # キャッシュの一番上に移動
      operations.append(operation)
    else:
      for i in range(N):
        p = pattern[i]
        if p != barcode[i]:  # 現在のバーコードと異なる場合
          operations.append((paper_order[i * 2], i * 2 + 1))
          paper_order[i * 2], paper_order[i * 2 + 1] = paper_order[i * 2 + 1], paper_order[i * 2]  # 紙の入れ替え
      barcode = get_barcode(papers, paper_order)  # バーコードを更新
    print(len(operations))  # 操作の数を出力
    for op in operations:
      print(op[0], op[1])  # 操作の詳細を出力
    total_cost += len(operations)

  print("total_cost:", total_cost, file=sys.stderr)  # 合計コストを標準エラー出力に出力


if __name__ == "__main__":
  main()