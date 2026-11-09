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

CACHE_WINDOW_WIDTH = 32  # キャッシュがのある窓の幅。2の累乗である必要がある。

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

def move_paper(paper_order: List[int], k: int, d: int) -> Tuple[Tuple[int, int], List[int]]:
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
  for i in range(N - CACHE_WINDOW_WIDTH):  # すべての窓を白と黒にする紙を作る
    paper = "." * N  # 初期状態は全て穴
    paper_white = paper[:i] + "0" + paper[i+1:]  # i番目の窓を白にする
    papers.append(paper_white)
    paper_black = paper[:i] + "1" + paper[i+1:]  # i番目の窓を黒にする
    papers.append(paper_black)
  # 残りの枚数はキャッシュとする
  depth = (K - 2 * (N - CACHE_WINDOW_WIDTH))  // CACHE_WINDOW_WIDTH  # 1つの窓あたりのキャッシュの深さ
  cache_dict = {}  # 紙の番号とキャッシュのindexの対応を保持する辞書
  for i in range(CACHE_WINDOW_WIDTH):
    white_list = []  # i番目の窓が白の紙の模様の番号を保持するリスト
    black_list = []  # i番目の窓が黒の紙の模様の番号を保持するリスト
    for j, paper in enumerate(patterns):  # patternsの中からi番目の窓が白か黒かを判定してリストに追加
      if j in cache_dict:
        continue  # すでにキャッシュに入っている紙はスキップ
      if paper[N - CACHE_WINDOW_WIDTH + i] == "0":
        white_list.append(j)
      elif paper[N - CACHE_WINDOW_WIDTH + i] == "1":
        black_list.append(j)
    for j in range(depth):
      if j % 2 == 0:
        paper = white_list.pop()  # i番目の窓が白の紙をキャッシュに入れる
      else:
        paper = black_list.pop()  # i番目の窓が黒の紙をキャッシュに入れる
      cache_paper = patterns[paper][:N - CACHE_WINDOW_WIDTH + i + 1] + "." * (CACHE_WINDOW_WIDTH - i - 1)  # キャッシュに入れる紙の模様を作る
      cache_dict[paper] = len(papers)  # キャッシュに入れた紙の番号とキャッシュのindexを対応付ける
      papers.append(cache_paper)  # キャッシュに紙を追加

  for paper in papers:
    print(paper)  # 紙の模様を出力

  paper_order: List[int] = list(range(K))  # 紙の順番を初期化
  bottom_list = [i * 2 + 1 for i in range(N - CACHE_WINDOW_WIDTH)]  # キャッシュ以外の紙の末尾indexを保持するリスト
  no_cache_bottom = bottom_list[-1]  # キャッシュ以外の紙の末尾index
  for i in range(CACHE_WINDOW_WIDTH):
    bottom = no_cache_bottom + (i + 1) * depth  # キャッシュの末尾indexを計算
    bottom_list.append(bottom)  # キャッシュの末尾indexをリストに追加

  # ic(papers)
  # ic(bottom_list)
  # ic(len(papers), len(bottom_list))
  # sys.exit()

  # ここからはこの解法固有の実装
  barcode = ["1"] * N  # 初期状態は全て黒
  for _ in range(R):
    order = int(input())  # 注文の番号を読み込む
    pattern = patterns[order]  # 注文に対応するバーコードのパターンを取得
    operations = []  # 入れ替え操作のリスト
    if paper_order[0] > no_cache_bottom:  # キャッシュが先頭にあったらそれを末尾に移動する
      # 変数pinchはまだ生きているので、それを使う
      operation, paper_order = move_paper(paper_order, paper_order[0], bottom_list[pinch])  # 紙をその窓の末尾に移動
      operations.append(operation)

    barcode = get_barcode(papers, paper_order)  # バーコードを更新

    if order in cache_dict:  # 注文のパターンがキャッシュに含まれている場合は、それを一番上に持っていって穴の部分を埋める
      cache_idx = cache_dict[order]  # キャッシュのindexを取得
      pinch = (cache_idx - no_cache_bottom - 1) // depth + N - CACHE_WINDOW_WIDTH
      # ic("cache hit", order, cache_idx, pinch)
      while top_idx(papers, paper_order, pinch) != cache_idx:  # キャッシュの紙が一番上に来るまで操作を繰り返す
        operation, paper_order = move_paper(paper_order, top_idx(papers, paper_order, pinch), bottom_list[pinch])  # 紙をその窓の末尾に移動
        operations.append(operation)
      # キャッシュの紙を全体の一番上に持っていく
      operation, paper_order = move_paper(paper_order, top_idx(papers, paper_order, pinch), 0)  # 紙を一番上に移動
      operations.append(operation)
      # 残りの窓の部分を埋める
      for i in range(pinch + 1, N):
        p = pattern[i]
        if p != barcode[i]:  # 現在のバーコードと異なる場合
          operation, paper_order = move_paper(paper_order, top_idx(papers, paper_order, i), bottom_list[i])  # 紙をその窓の末尾に移動
          operations.append(operation)
    else:
      # ic("cache miss", order)
      for i in range(N):
        p = pattern[i]
        if p != barcode[i]:  # 現在のバーコードと異なる場合
          operation, paper_order = move_paper(paper_order, top_idx(papers, paper_order, i), bottom_list[i])  # 紙をその窓の末尾に移動
          operations.append(operation)
    print(len(operations))  # 操作の数を出力
    for op in operations:
      print(op[0], op[1])  # 操作の詳細を出力
    total_cost += len(operations)

  print("total_cost:", total_cost, file=sys.stderr)  # 合計コストを標準エラー出力に出力


if __name__ == "__main__":
  main()