modExp :: (Integral a, Eq a) => a -> a -> a
modExp 1 k = 2 `mod` k
modExp n k
  | n `mod` 2 == 0 = (modExp (n `div` 2) k) * (modExp (n `div` 2) k)
  | otherwise = (modExp (n `div` 2) k) * (modExp (n `div` 2) k) * modExp 1 k

main = do
  x <- readLn
  let w = (modExp (x) (10 ^ 9 + 1))
  print w
