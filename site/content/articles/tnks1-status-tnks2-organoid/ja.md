WNT依存性のマウス腸オルガノイドで、TNKS1の状態を変えると、TNKS2選択阻害薬TDI-012804に対する濃度反応が変わるか。Zimmermanらの原著本文にある[Fig. 6d](https://www.nature.com/articles/s41589-026-02358-z#Fig6)の対応箇所から、同じApc変異背景で比較された三群の半最大効果濃度（\(\mathrm{EC}_{50}\)）の報告値を採り、倍率を再計算した ([1](#ref-1))。

## ノックアウトと片アレル欠失を分けて比較する

原著本文が報告した\(\mathrm{EC}_{50}\)は、Tnks1ノックアウトで59.1 nM、ヘテロ接合欠失で199.6 nM、両アレルを保持する群で1.1 µMだった。1.1 µMを1,100 nMとして計算すると、保持群とノックアウト群の比は18.6倍、保持群とヘテロ接合群の比は5.5倍、ヘテロ接合群とノックアウト群の比は3.4倍となる。前二者は著者の約19倍と5.5倍の記載と整合する。入力は丸め済みであり、これらの比に独立した精度はない。

この並びは、TNKS1の状態を「欠損あり」と一括りにすると、片アレル欠失とノックアウトで異なる感受性を見落とすことを示す。濃度反応はこのモデルの測定条件に依存する。\(\mathrm{EC}_{50}\)は効果の大きさの上限や細胞内の遊離薬物濃度を示さない。ヒト腫瘍の低発現を同じ遺伝子型とみなしたり、臨床の治療域を推定したりするには別のデータが必要になる。

## データとコードの公開状況

[再計算用ZIP](shared/tnks1-status-tnks2-organoid/companion.zip)で `python analysis.py` を実行すると本文の値を再現できる。

## 参照

1. <a id="ref-1"></a> Zimmerman, J., Malone, B. F., Chu, K., Finkin-Groner, E., Sun, S., Liang, R., Bahadur, S., Foronda, M., Schatoff, E. M., Granowsky, E., Madorsky, F., Goswami, S., Katti, A., Leach, B., Alcorn, H., Tammela, T., Hopkins, B., Fukase, Y., Khan, T., . . . Dow, L. E. (2026). A selective TNKS2 inhibitor for tumor-restricted WNT suppression. *Nature Chemical Biology*. [https://doi.org/10.1038/s41589-026-02358-z](https://doi.org/10.1038/s41589-026-02358-z)
