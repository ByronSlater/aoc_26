module Day01 (parse, part1, part2) where

parseInstruction :: String -> Int
parseInstruction ('R' : xs) = read xs
parseInstruction ('L' : xs) = -(read xs)
parseInstruction [] = error "Null string"
parseInstruction _ = error "Unsupported Instruction String"

parse :: String -> [Int]
parse = map parseInstruction . lines

moveOnce :: Int -> Int -> Int
moveOnce position delta = (position + delta) `mod` 100

part1 :: [Int] -> Int
part1 = snd . foldl' moveInstruction (50, 0)
 where
  moveInstruction (position, count) amount =
    let
      newPosition = (position + amount) `mod` 100
      newCount = count + if newPosition == 0 then 1 else 0
     in
      (newPosition, newCount)

part2 :: [Int] -> Int
part2 = snd . foldl' moveInstruction (50, 0)
 where
  moveInstruction (position, count) amount =
    moveClicks position count (signum amount) (abs amount)

  moveClicks position count _ 0 = (position, count)
  moveClicks position count delta clicks =
    let
      newPosition = moveOnce position delta
      newCount = count + if newPosition == 0 then 1 else 0
     in
      moveClicks newPosition newCount delta (clicks - 1)
